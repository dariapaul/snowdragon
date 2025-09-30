# Here are all the important parameters for the data preprocssing

# Set folder location of smp data (pnt format)
SMP_LOC = "/home/dariapaul/work/proj_smp/data/labelled_data/snowdragon_ready/"
# Set file location of temperature data
T_LOC = "/home/julia/Documents/University/BA/Data/Arctic/MOSAiC_ICE_Temperature.csv"
# Set folder name were export files get saved
EXP_LOC = "data/smp_profiles"
# Set folder name for evaluation data
EVAL_LOC = "/home/dariapaul/work/proj_smp/data/labelled_data/snowdragon_ready/evaluation/"

# Example profiles - one for plotting and the folder where they live
EXAMPLE_SMP_NAME = "S43M0563"
EXAMPLE_SMP_PATH = "/home/dariapaul/work/proj_smp/data/labelled_data/PS118/"

# filenames where data, normalized data and preprocessed data is stored
SMP_ORIGINAL_NPZ = "data/smp_profiles.npz" # data/all_smp_profiles.npz
SMP_NORMALIZED_NPZ = "data/smp_profiles_normalized.npz"
SMP_PREPROCESSED_TXT = "data/preprocess_k5.txt" # data/preprocessed_data.txt

# labels used for machine learning / classification
# excludes ground, surface, unlabelled, rare ones you are not including etc
USED_LABELS = [4.0, 5.0, 6.0, 7.0, 8.0, 17.0]
# simply set this to an empty list if you have no rare labels!
RARE_LABELS = [17.0]

# labels for the different grain type markers
LABELS = {
    "not_labelled": 0, # DO NOT CHANGE THAT ONE
    "surface": 1, # DO NOT CHANGE THAT ONE
    "ground": 2, # DO NOT CHANGE THAT ONE
    "ns": 3,
    "ws": 4,
    "df": 5,
    "fc": 6,
    "dh": 7,
    "mf": 8,
    "if": 9,
    "sh": 10,
    "rare": 17,
}

# ATTENTION: rare is also added to the dict during preprocessing (sum_up_labels)!
ANTI_LABELS = {
    0: "not_labelled", # DO NOT CHANGE THAT ONE
    1: "surface", # DO NOT CHANGE THAT ONE
    2: "ground", # DO NOT CHANGE THAT ONE
    3: "ns",
    4: "ws",
    5: "df",
    6: "fc",
    7: "dh",
    8: "mf",
    9: "if",
    10: "sh",
    17: "rare",
}

ANTI_LABELS_LONG = {
    0: "Not labelled", # DO NOT CHANGE THAT ONE
    1: "Surface", # DO NOT CHANGE THAT ONE
    2: "Ground", # DO NOT CHANGE THAT ONE
    3: "New Snow",
    4: "Wind Slab",
    5: "Fragmented/Rounded Grains",
    6: "Faceted Grains",
    7: "Depth Hoar",
    8: "Melt-freeze Forms",
    9: "Ice Formation",
    10: "Surface Hoar",
    17: "Rare",
}

COLORS = {
    0: "dimgray",
    1: "chocolate",
    2: "darkslategrey",
    3: "lightseagreen", #20b2aa
    4: "lightsteelblue", #b0c4de
    5: "midnightblue", #191970 # "mediumaquamarine"
    6: "tomato", #ff6347
    7: "mediumvioletred",
    8: "firebrick",
    9: "lightgreen",
    10: "orange",
    11: "paleturquoise", #afeeee
    # 12: "gold", #ffd700
    # 13: "orchid",
    # 14: "fuchsia",
    # 15: "saddlebrown",
    # 16: "green", #2ca02c
    17: "blue", #0000ff
}

# arguments for Preprocessing
PARAMS = {
    "sum_mm": 1,
    "gradient": True,
    "window_size": [4, 12],
    "window_type": "gaussian",
    "window_type_std": 1,
    "rolling_cols": ["mean_force", "var_force", "min_force", "max_force"],
    "poisson_cols": ["median_force", "lambda", "delta", "L"],
}

# Colors for the different models
# TODO: Pick good colors
MODEL_COLORS02 = {
    "Majority Vote": "grey",
    "K-means": "fuchsia",
    "Gaussian Mixture Model": "orchid",
    "Bayesian Gaussian Mixture Model": "palevioletred",
    "Self Trainer": "plum",
    "Label Propagation": "blueviolet",
    "Random Forest": "indigo",
    "Balanced Random Forest": "darkblue",
    "Support Vector Machine": "blue",
    "K-nearest Neighbors": "royalblue",
    "Easy Ensemble": "dodgerblue",
    "LSTM": "green",
    "BLSTM": "springgreen",
    "Encoder Decoder": "lime",
}

MODEL_LABELS = {
    "baseline": "Majority Vote",
    "bmm": "Bayesian Gaussian Mixture Model",
    "gmm": "Gaussian Mixture Model",
    "kmeans": "K-means",
    "self_trainer": "Self Trainer",
    "label_spreading": "Label Propagation",
    "easy_ensemble": "Easy Ensemble",
    "knn": "K-nearest Neighbors",
    "rf": "Random Forest",
    "rf_bal": "Balanced Random Forest",
    "svm": "Support Vector Machine",
    "lstm": "LSTM",
    "blstm": "BLSTM",
    "enc_dec": "Encoder Decoder"
}

# experimenting with the colors
# group 01: GRAY - baseline
# group 02: ORANGE/RED semi-supervised
#   kmeans, gmm, bgm, self-trainer, label propagation
# group 03: BLUE supervised
#   random forest, rf balanced, svm, knn, easy ensemble
# group 04: GREEN ANNs
#   lstm, blstm, enc dec
MODEL_COLORS = {
    "Majority Vote": "grey",
    "K-means": "xkcd:dandelion",
    "Gaussian Mixture Model": "xkcd:golden rod",
    "Bayesian Gaussian Mixture Model": "xkcd:orange",
    "Self Trainer": "xkcd:red",
    "Label Propagation": "xkcd:crimson",
    "Random Forest": "indigo",
    "Balanced Random Forest": "navy",
    "Support Vector Machine": "blue",
    "K-nearest Neighbors": "xkcd:sky blue",
    "Easy Ensemble": "xkcd:light teal",
    "LSTM": "xkcd:green apple", #"xkcd:slime green" #apple
    "BLSTM": "xkcd:emerald",
    "Encoder Decoder": "xkcd:forest green",
}

# Selection of snow layer types that we use
# TODO: Turn into dictionary with colors?
# Sorted by amount of examples?
SNOW_TYPES_SELECTION = ["rgwp", "dh", "dhid", "dhwp", "mfdh", "pp", "rare"]
