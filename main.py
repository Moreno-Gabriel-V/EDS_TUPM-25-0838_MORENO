from modules.loader import load_dataset

from modules.cleaner import (
    clean_dataset,
    apply_filter,
    save_dataset
)

from modules.statistics_analysis import (
    descriptive_statistics
)

from modules.visualizations import (
    run_visualizations
)

from modules.machine_learning import (
    run_model
)

from modules.animations import (
    run_animations
)


# ====================================
# LOAD DATASET
# ====================================
df = load_dataset()

# ====================================
# CLEAN DATA
# ====================================
df = clean_dataset(df)

# ====================================
# APPLY FILTER
# ====================================
df = apply_filter(df)

# ====================================
# SAVE CLEANED DATASET
# ====================================
save_dataset(df)

# ====================================
# DESCRIPTIVE STATISTICS
# ====================================
descriptive_statistics(df)

# ====================================
# VISUALIZATIONS
# ====================================
run_visualizations(df)

# ====================================
# ANIMATIONS
# ====================================
run_animations(df)

# ====================================
# MACHINE LEARNING
# ====================================
run_model(df)

print("PROJECT COMPLETED")