import FWCore.ParameterSet.Config as cms

process = cms.Process("TRACKMATCH")
from SimTracker.TrackAssociatorProducers.trackAssociatorByHits_cfi import *

process.load('Configuration.StandardSequences.Services_cff')
process.load('SimGeneral.HepPDTESSource.pythiapdt_cfi')
process.load('FWCore.MessageService.MessageLogger_cfi')
process.load('Configuration.EventContent.EventContent_cff')
process.load('SimGeneral.MixingModule.mix_POISSON_average_cfi')
process.load("SimGeneral.MixingModule.trackingTruthProducerSelection_cfi")
process.load('Configuration.Geometry.GeometryExtended2026D110Reco_cff')
process.load('Configuration.StandardSequences.MagneticField_cff')
process.load('Configuration.StandardSequences.Digi_cff')
process.load('Configuration.StandardSequences.L1TrackTrigger_cff')
process.load('Configuration.StandardSequences.SimL1Emulator_cff')
process.load('Configuration.StandardSequences.DigiToRaw_cff')
process.load('HLTrigger.Configuration.HLT_75e33_cff')
process.load('Configuration.StandardSequences.EndOfProcess_cff')
process.load('Configuration.StandardSequences.FrontierConditions_GlobalTag_cff')
from Configuration.AlCa.GlobalTag import GlobalTag

# Impostiamo il GlobalTag. Usa quello che è appropriato per il tuo scenario.
process.GlobalTag = GlobalTag(process.GlobalTag, 'auto:phase2_realistic_T33', '')
# Servizi standard
process.load("Configuration.StandardSequences.Services_cff")
process.load("SimTracker.TrackAssociatorProducers.trackAssociatorByHits_cfi")
process.load("SimGeneral.TrackingAnalysis.simHitTPAssociation_cfi")

# Input
process.source = cms.Source("PoolSource",
    fileNames = cms.untracked.vstring('file:/lustre/cms/store/user/fnenna/DsTau3Mu_pythia8_Phase2_14TeV_PU200/140X_mcPhase2_DsTau3Mu_14TeV_PU200_onlyGEMneg_GEN-SIM-DIGI-RAW_trackingParticle_prova4/250727_103821/0000/DsTau3Mu_GEN-SIM-DIGI-RAW_Phase2_2.root')
)

process.maxEvents = cms.untracked.PSet(
    input = cms.untracked.int32(100)  # Non 0!
)

process.simHitTPAssocProducer = cms.EDProducer("SimHitTPAssociationProducer",
    simHitSrc = cms.VInputTag(cms.InputTag('g4SimHits','MuonDTHits'),
    cms.InputTag('g4SimHits','MuonCSCHits'),
    cms.InputTag('g4SimHits','MuonRPCHits'),
    cms.InputTag('g4SimHits','TrackerHitsTIBLowTof'),
    cms.InputTag('g4SimHits','TrackerHitsTIBHighTof'),
    cms.InputTag('g4SimHits','TrackerHitsTIDLowTof'),
    cms.InputTag('g4SimHits','TrackerHitsTIDHighTof'),
    cms.InputTag('g4SimHits','TrackerHitsTOBLowTof'),
    cms.InputTag('g4SimHits','TrackerHitsTOBHighTof'),
    cms.InputTag('g4SimHits','TrackerHitsTECLowTof'),
    cms.InputTag('g4SimHits','TrackerHitsTECHighTof'),
    cms.InputTag( 'g4SimHits','TrackerHitsPixelBarrelLowTof'),
    cms.InputTag('g4SimHits','TrackerHitsPixelBarrelHighTof'),
    cms.InputTag('g4SimHits','TrackerHitsPixelEndcapLowTof'),
    cms.InputTag('g4SimHits','TrackerHitsPixelEndcapHighTof') ),
    trackingParticleSrc = cms.InputTag("mix", "MergedTrackTruth")  # Questo è un esempio, potrebbe essere diverso nel tuo caso
)


# Modulo EDProducer per associazione tracce
process.tptoMuTrackAssociation = cms.EDProducer('TrackAssociatorEDProducer',
    associator = cms.InputTag('trackAssociatorByHits'),
    label_tp = cms.InputTag("mix", "MergedTrackTruth"),
    label_tr = cms.InputTag("generalTracks")
)

# 🔹 Aggiungi il tuo modulo di analisi (EDAnalyzer aggiornato a edm::one::EDAnalyzer<>)
process.effAnalyzer = cms.EDAnalyzer("TrackEfficiency",
    trackingParticleTag = cms.InputTag("mix", "MergedTrackTruth"),
    simToRecoAssociation = cms.InputTag("tptoMuTrackAssociation")
)

# 🔁 Path: esegue l'associazione + il tuo analizzatore
process.path = cms.Path(
    process.simHitTPAssocProducer +   # 🔹 Prima questo!
    process.trackAssociatorByHits +
    process.tptoMuTrackAssociation +
    process.effAnalyzer
)

# Output opzionale
process.output = cms.OutputModule("PoolOutputModule",
    fileName = cms.untracked.string("outputEvent.root"),
    outputCommands = cms.untracked.vstring(
        'keep *'
    )
)

process.outpath = cms.EndPath(process.output)
process.schedule = cms.Schedule(process.path, process.outpath)
