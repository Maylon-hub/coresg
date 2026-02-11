import numpy as np
cimport numpy as np

ctypedef double DTYPE_t
ctypedef np.float64_t DTYPE_t_deprecated

ctypedef long long ITYPE_t

ctypedef fused int32_or_int64:
    int
    long long
