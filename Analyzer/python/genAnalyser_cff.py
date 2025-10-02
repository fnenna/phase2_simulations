import FWCore.ParameterSet.Config as cms

process = cms.Process('Tau3MuSkim')

import copy

process.load("FWCore.MessageService.MessageLogger_cfi")
process.load("TrackingTools/TransientTrack/TransientTrackBuilder_cfi")
process.load("Configuration.StandardSequences.MagneticField_cff")
process.load('Configuration.StandardSequences.FrontierConditions_GlobalTag_cff')
process.load("TrackingTools.TransientTrack.TransientTrackBuilder_cfi")
process.load('Configuration.StandardSequences.Services_cff')
process.load('SimGeneral.HepPDTESSource.pythiapdt_cfi')
process.load('Configuration.EventContent.EventContent_cff')
process.load('Configuration/Geometry/GeometryExtended2026D110Reco_cff')
process.load('Configuration.StandardSequences.MagneticField_AutoFromDBCurrent_cff')
process.load('Configuration.StandardSequences.EndOfProcess_cff')
#process.load("TrackingTools.TransientTrack.TransientTrackBuilder_cfi")


process.GlobalTag.globaltag = '140X_mcRun4_realistic_v6' #Run4MC 
process.maxEvents = cms.untracked.PSet( input = cms.untracked.int32(-1) )

process.source = cms.Source("PoolSource",
    fileNames = cms.untracked.vstring(
       'file:/lustrehome/felicenenna/tau3mu/new_al9/CMSSW_14_0_17/src/Utilities/file_root_di_prova/step3_TenMuPt7_inMINIAODSIM.root'
    )
)


process.TFileService = cms.Service("TFileService",
                                   fileName = cms.string("TreeMC_GEMsegm.root"))

                           

process.TreeMaker = cms.EDAnalyzer("GenAnalyzer_segments",
                                      recomuonLabel=cms.InputTag("muons"),
                                      muonLabel=cms.InputTag("slimmedMuons"),
                                      genParticleLabel=cms.InputTag("prunedGenParticles"),
                                      TracksLabel = cms.InputTag("packedPFCandidates"),
                                      GEMSegmentCollectionLabel = cms.InputTag("gemSegments"),
                                      CSCSegmentCollectionLabel = cms.InputTag("cscSegments")
)


process.Tau3MuSkim = cms.Path( process.TreeMaker )
