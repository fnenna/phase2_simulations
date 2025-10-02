from CRABClient.UserUtilities import config, getUsername
config = config()

config.General.requestName = '140X_mcRun4_TenMuPt_1_7_newMINIAOD_ANA_arbitrationBestToTrackOnly_newCustomArbitration_v2'
config.General.workArea = 'crab_projects'
config.General.transferOutputs = True
config.General.transferLogs = True

config.JobType.pluginName = 'Analysis'
config.JobType.psetName = '/lustrehome/felicenenna/tau3mu/new_al9/CMSSW_14_0_17/src/GenAnalyser/GenAnalyzer/python/genAnalyser_cff.py'
#config.Data.inputDataset = '/TenMuPt_1_7_Phase2/fnenna-140X_mcRun4_TenMuPt_1_7_RECO_RECOSIM_newPAT_VALIDATION_DQM_noGEMArbitration-120e6b607be00ac8425f723bded7b11f/USER'
#config.Data.inputDataset = '/TenMuPt_1_7_Phase2/fnenna-140X_mcRun4_TenMuPt_1_7_RECO_RECOSIM_newPAT_VALIDATION_DQM_noArbitration-120e6b607be00ac8425f723bded7b11f/USER'
#config.Data.inputDataset = '/TenMuPt_1_7_Phase2/fnenna-140X_mcRun4_TenMuPt_1_7_RECO_RECOSIM_newPAT_VALIDATION_DQM_noGEMArbitration_noPU-120e6b607be00ac8425f723bded7b11f/USER'
#with aribtration-->
#config.Data.inputDataset = '/TenMuPt_1_7_Phase2/fnenna-140X_mcRun4_TenMuPt_1_7_RECO_RECOSIM_newPAT_VALIDATION_DQM-cf820138e0d60833fdb1e7efac093e2c/USER'
#config.Data.inputDataset = '/TenMuPt_1_7_Phase2/fnenna-140X_mcRun4_TenMuPt_1_7_RECO_RECOSIM_newPAT_VALIDATION_DQM_arbitrationBestToTrackOnly-120e6b607be00ac8425f723bded7b11f/USER'
#config.Data.inputDataset = '/TenMuPt_1_7_Phase2/fnenna-140X_mcRun4_TenMuPt_1_7_RECO_RECOSIM_newPAT_VALIDATION_DQM_arbitrationBestToTrackOnly_v2-120e6b607be00ac8425f723bded7b11f/USER'
#config.Data.inputDataset = '/TenMuPt_1_7_Phase2/fnenna-140X_mcRun4_TenMuPt_1_7_RECO_RECOSIM_newPAT_VALIDATION_DQM_newCustomArbitration-120e6b607be00ac8425f723bded7b11f/USER'
config.Data.inputDataset = '/TenMuPt_1_7_Phase2/fnenna-140X_mcRun4_TenMuPt_1_7_RECO_RECOSIM_newPAT_VALIDATION_DQM_newCustomArbitration_v2-120e6b607be00ac8425f723bded7b11f/USER'
config.Data.splitting = 'FileBased'
config.Data.inputDBS = 'phys03'
config.Data.unitsPerJob = 10
config.JobType.numCores = 1
config.JobType.maxMemoryMB = 5000
config.Data.publication = False
config.Data.outputDatasetTag = "140X_mcRun4_TenMuPt_1_7_newMINIAOD_ANA_arbitrationBestToTrackOnly_newCustomArbitration_v2"

config.Site.storageSite = 'T2_IT_Bari'
config.JobType.allowUndistributedCMSSW = True
config.Site.ignoreGlobalBlacklist  = True