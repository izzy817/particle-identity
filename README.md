# particle-identity
ML of PID via dE/dx


project_root/
│.txt
├── data/                           
│   ├── __init__.py                 
│   ├── loader.py                   
│   └── preprocessing.py           
│
├── evaluation/                     
│   ├── __init__.py 
│   ├── metrics.py   
│   ├── pid.py                      # PID calculate (U)
│   └── plots.py                    # drawing (U)
│
├── models/                        
│   ├── __init__.py                 
│   ├── predict.py                
│   └── train.py                   
│
├── notebooks/                      
│   └── run_baseline.i...           # main
│
└── utils/                          # Aid function
    ├── __init__.py                 
    ├── config.py                   
    ├── helpers.py                  
    ├── preprocessing....           
    ├── dedx_sample_e...            