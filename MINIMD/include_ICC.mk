CC  = icc
CXX = mpiicpc
FC  = ifort
LINKER = $(CXX)

ifeq ($(TYPE), novec)
OPTS     = -Ofast -no-vec
else ifeq ($(TYPE), SSE)
OPTS     = -Ofast -xSSE4.2  -DUSE_SIMD
else ifeq ($(TYPE), AVX2)
OPTS     = -Ofast -xAVX2  -DUSE_SIMD
else
OPTS     = -Ofast -xCORE-AVX512 -qopt-zmm-usage=high  -DUSE_SIMD
endif

CFLAGS   = -w $(PROFILE) -restrict $(OPTS) $(PROFILE) -diag-disable=10441
CXXFLAGS = -w $(CFLAGS) -diag-disable=10441
ASFLAGS  = -masm=intel
FCFLAGS  =
LFLAGS   = -w $(PROFILE) $(OPTS) -diag-disable=10441
DEFINES  = -D_GNU_SOURCE  -DNOCHUNK  -DLIKWID_PERFMON -diag-disable=10441
INCLUDES = $(MPIINC) $(LIKWID_INC)
LIBS     = $(LIKWID_LIB) -llikwid
