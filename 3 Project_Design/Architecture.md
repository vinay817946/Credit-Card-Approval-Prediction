# \# System Architecture

# 

# \## Overview

# 

# The Credit Card Approval Prediction System follows a three-tier architecture consisting of:

# 

# 1\. Presentation Layer

# 2\. Application Layer

# 3\. Data \& Machine Learning Layer

# 

# \---

# 

# \## Architecture Diagram

# 

# &#x20;               +----------------------+

# &#x20;               |      User            |

# &#x20;               +----------+-----------+

# &#x20;                          |

# &#x20;                          |

# &#x20;                          v

# &#x20;             +--------------------------+

# &#x20;             |     Flask Web App        |

# &#x20;             | (HTML, CSS, Bootstrap)   |

# &#x20;             +-----------+--------------+

# &#x20;                         |

# &#x20;                         |

# &#x20;                         v

# &#x20;            +----------------------------+

# &#x20;            | Data Preprocessing Module  |

# &#x20;            +------------+---------------+

# &#x20;                         |

# &#x20;                         |

# &#x20;                         v

# &#x20;             +---------------------------+

# &#x20;             | Machine Learning Model    |

# &#x20;             | Random Forest (Best)      |

# &#x20;             +------------+--------------+

# &#x20;                         |

# &#x20;                         |

# &#x20;                         v

# &#x20;             +---------------------------+

# &#x20;             | Prediction Result         |

# &#x20;             | Approved / Rejected       |

# &#x20;             +---------------------------+

# 

# \---

# 

# \## Components

# 

# \### Presentation Layer

# 

# \- HTML

# \- CSS

# \- Bootstrap

# \- JavaScript

# 

# Responsibilities:

# \- Accept applicant information

# \- Display prediction results

# \- Provide user-friendly interface

# 

# \---

# 

# \### Application Layer

# 

# Flask Application

# 

# Responsibilities

# 

# \- Receive input

# \- Validate data

# \- Perform preprocessing

# \- Call prediction model

# \- Return prediction

# 

# \---

# 

# \### Machine Learning Layer

# 

# Contains

# 

# \- Logistic Regression

# \- Decision Tree

# \- Random Forest

# \- XGBoost

# 

# Responsibilities

# 

# \- Train models

# \- Predict approval

# \- Compare accuracy

# \- Save best model

# 

# \---

# 

# \### Deployment Layer

# 

# IBM Watson Machine Learning

# 

# Responsibilities

# 

# \- Cloud Deployment

# \- REST Prediction API

# \- Scalable Inference

