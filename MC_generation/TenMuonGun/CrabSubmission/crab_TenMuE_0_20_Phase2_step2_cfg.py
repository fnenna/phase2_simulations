from CRABClient.UserUtilities import config, getUsername
config = config()

config.General.requestName = '140X_mcRun4_TenMuPt_1_7_RECO_RECOSIM_newPAT_VALIDATION_DQM_newCustomArbitration_v3'
config.General.workArea = 'crab_projects'
config.General.transferOutputs = True
config.General.transferLogs = True

config.JobType.pluginName = 'Analysis'
config.JobType.psetName = '/lustrehome/felicenenna/tau3mu/new_al9/CMSSW_14_0_17/src/MC_generation/TenMuonGun/python/TenMuPt_step3_MiniAOD_PU200.py'
'''
config.Data.userInputFiles = ['/store/user/fnenna/CRAB_UserFiles/140X_mcRun4_TenMuE_0_200_GEN-SIM-DIGI-RAW/250126_172317/0000/step2_newEta_1.root',
                              '/store/user/fnenna/CRAB_UserFiles/140X_mcRun4_TenMuE_0_200_GEN-SIM-DIGI-RAW/250126_172317/0000/step2_newEta_2.root',
                              '/store/user/fnenna/CRAB_UserFiles/140X_mcRun4_TenMuE_0_200_GEN-SIM-DIGI-RAW/250126_172317/0000/step2_newEta_3.root',
                              '/store/user/fnenna/CRAB_UserFiles/140X_mcRun4_TenMuE_0_200_GEN-SIM-DIGI-RAW/250126_172317/0000/step2_newEta_4.root',
                              '/store/user/fnenna/CRAB_UserFiles/140X_mcRun4_TenMuE_0_200_GEN-SIM-DIGI-RAW/250126_172317/0000/step2_newEta_5.root',
                              '/store/user/fnenna/CRAB_UserFiles/140X_mcRun4_TenMuE_0_200_GEN-SIM-DIGI-RAW/250126_172317/0000/step2_newEta_6.root',
                              '/store/user/fnenna/CRAB_UserFiles/140X_mcRun4_TenMuE_0_200_GEN-SIM-DIGI-RAW/250126_172317/0000/step2_newEta_7.root',
                              '/store/user/fnenna/CRAB_UserFiles/140X_mcRun4_TenMuE_0_200_GEN-SIM-DIGI-RAW/250126_172317/0000/step2_newEta_8.root',
                              '/store/user/fnenna/CRAB_UserFiles/140X_mcRun4_TenMuE_0_200_GEN-SIM-DIGI-RAW/250126_172317/0000/step2_newEta_9.root',
                              '/store/user/fnenna/CRAB_UserFiles/140X_mcRun4_TenMuE_0_200_GEN-SIM-DIGI-RAW/250126_172317/0000/step2_newEta_10.root']
'''
config.Data.outputPrimaryDataset = "TenMuPt_1_7_Phase2"
config.Data.userInputFiles = open('/lustrehome/felicenenna/tau3mu/new_al9/CMSSW_14_0_17/src/MC_generation/TenMuonGun/CrabSubmission/lista_root.txt').readlines()
#config.Data.inputDBS = 'phys03'
#config.Data.inputDataset = '/TenMuPt_1_7_Phase2/fnenna-140X_mcRun4_TenMuPt_1_7_GEN-SIM-DIGI-RAW-4f1f7f66fcfe5c1bcf578103d94fbc68/USER'
config.Data.splitting = 'FileBased'
config.Data.unitsPerJob = 1
config.Data.totalUnits = 10
config.JobType.numCores = 4
config.JobType.maxMemoryMB = 8000
config.Data.publication = True
config.Data.outputDatasetTag = '140X_mcRun4_TenMuPt_1_7_RECO_RECOSIM_newPAT_VALIDATION_DQM_newCustomArbitration_v3'

config.Site.storageSite = 'T2_IT_Bari'
config.JobType.allowUndistributedCMSSW = True
config.Site.ignoreGlobalBlacklist  = True
config.Site.whitelist = ['T2_CH_CERN','T2_IT_Bari']