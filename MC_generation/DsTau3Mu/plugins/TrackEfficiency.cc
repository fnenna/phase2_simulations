#include "FWCore/Framework/interface/Frameworkfwd.h"
#include "FWCore/Framework/interface/one/EDAnalyzer.h"
#include "FWCore/Framework/interface/Event.h"
#include "FWCore/Framework/interface/MakerMacros.h"
#include "FWCore/ParameterSet/interface/ParameterSet.h"
#include "FWCore/Utilities/interface/InputTag.h"
#include "DataFormats/Common/interface/Handle.h"

#include "SimDataFormats/TrackingAnalysis/interface/TrackingParticle.h"
#include "SimDataFormats/TrackingAnalysis/interface/TrackingParticleFwd.h"
#include "SimDataFormats/Associations/interface/TrackAssociation.h"

#include "DataFormats/TrackReco/interface/Track.h"

#include "TFile.h"
#include "TTree.h"
#include <iostream>

class TrackEfficiency : public edm::one::EDAnalyzer<edm::one::SharedResources> {
    public:
      explicit TrackEfficiency(const edm::ParameterSet&);
      ~TrackEfficiency() override {}
    
      void beginJob() override;
      void analyze(const edm::Event&, const edm::EventSetup&) override;
      void endJob() override;
    
    private:
      edm::InputTag tpTag_;
      edm::InputTag simToRecoTag_;
      edm::EDGetTokenT<TrackingParticleCollection> tpToken_;
      edm::EDGetTokenT<reco::SimToRecoCollection> simToRecoToken_;
    
      TTree* tree_;
      TFile* outputFile_;
    
      float tp_pt_, tp_eta_, tp_phi_;
      float reco_pt_, reco_eta_, reco_phi_;
      int matched_;
      int pdgId_;
    };
    
    TrackEfficiency::TrackEfficiency(const edm::ParameterSet& iConfig)
      : tpTag_(iConfig.getParameter<edm::InputTag>("trackingParticleTag")),
        simToRecoTag_(iConfig.getParameter<edm::InputTag>("simToRecoAssociation"))
    {
      tpToken_ = consumes<TrackingParticleCollection>(tpTag_);
      simToRecoToken_ = consumes<reco::SimToRecoCollection>(simToRecoTag_);
    }
    
    void TrackEfficiency::beginJob() {
      outputFile_ = new TFile("trackEfficiency.root", "RECREATE");
      tree_ = new TTree("effTree", "Tracking efficiency info");
    
      tree_->Branch("tp_pt", &tp_pt_);
      tree_->Branch("tp_eta", &tp_eta_);
      tree_->Branch("tp_phi", &tp_phi_);
      tree_->Branch("reco_pt", &reco_pt_);
      tree_->Branch("reco_eta", &reco_eta_);
      tree_->Branch("reco_phi", &reco_phi_);
      tree_->Branch("matched", &matched_);
      tree_->Branch("pdgId", &pdgId_);
    }
    
    void TrackEfficiency::analyze(const edm::Event& iEvent, const edm::EventSetup&) {
      edm::Handle<TrackingParticleCollection> tpHandle;
      iEvent.getByToken(tpToken_, tpHandle);
    
      edm::Handle<reco::SimToRecoCollection> simToRecoHandle;
      iEvent.getByToken(simToRecoToken_, simToRecoHandle);
    
      for (size_t i = 0; i < tpHandle->size(); ++i) {
        TrackingParticleRef tpRef(tpHandle, i);
        const auto& tp = *tpRef;
    
        tp_pt_ = tp.pt();
        tp_eta_ = tp.eta();
        tp_phi_ = tp.phi();
        matched_ = 0;
        pdgId_ = tp.pdgId();
    
        reco_pt_ = -99;
        reco_eta_ = -99;
        reco_phi_ = -99;
    
        auto found = simToRecoHandle->find(tpRef);
        if (found != simToRecoHandle->end() && !found->val.empty()) {
          matched_ = 1;
    
          edm::RefToBase<reco::Track> trackBase = found->val.begin()->first;
          const reco::Track* track = dynamic_cast<const reco::Track*>(trackBase.get());
    
          if (track) {
            reco_pt_ = track->pt();
            reco_eta_ = track->eta();
            reco_phi_ = track->phi();
          }
        }
    
        tree_->Fill();
      }
    }
    
    void TrackEfficiency::endJob() {
      outputFile_->cd();
      tree_->Write();
      outputFile_->Close();
      delete outputFile_;
    }
    
    DEFINE_FWK_MODULE(TrackEfficiency);
    