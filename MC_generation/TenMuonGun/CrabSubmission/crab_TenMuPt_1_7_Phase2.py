from CRABClient.UserUtilities import config, getUsername
config = config()

config.General.requestName = '140X_mcRun4_TenMuPt_1_7_GEN-SIM'
config.General.workArea = 'crab_projects'
config.General.transferOutputs = True
config.General.transferLogs = True

config.JobType.pluginName = 'PrivateMC'
config.JobType.psetName = '/lustrehome/felicenenna/tau3mu/new_al9/CMSSW_14_0_17/src/MC_generation/TenMuonGun/python/TenMuPt_1_7_pythia8_cfi_GEN_SIM.py'
config.Data.outputPrimaryDataset = 'TenMuPt_1_7_Phase2'
config.Data.splitting = 'EventBased'
config.Data.lumisPerFile = 200
config.Data.unitsPerJob = 500
NJOBS = 100
config.Data.totalUnits = config.Data.unitsPerJob * NJOBS
config.JobType.numCores = 1
config.JobType.maxMemoryMB = 4000
config.Data.publication = True
config.Data.outputDatasetTag = '140X_mcRun4_TenMuPt_1_7_GEN-SIM'

config.Site.storageSite = 'T2_IT_Bari'
config.JobType.allowUndistributedCMSSW = True
config.Site.ignoreGlobalBlacklist  = True