"""US12032130B2/table-1: wide-angle lens, 6 elements, 3.312 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.312 / 2.24
HALF_FIELD = 62.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -2.131, None),  # 1: stop
    (-6.827, 0.35, (1.5444, 55.82)),
    (9.725, 1.115, None),
    (2.449, 0.522, (1.5444, 55.82)),
    (22.808, 0.34, None),  # 5
    (-25.684, 0.57, (1.5444, 55.82)),
    (-2.016, 0.02, None),
    (7.81, 0.255, (1.661, 20.53)),
    (2.586, 0.58, None),
    (-5.502, 1.388, (1.5444, 55.82)),  # 10
    (-1.106, 0.385, None),
    (12.809, 0.467, (1.5876, 29.04)),
    (1.163, 0.607, None),
    (INF, 0.21, (1.5168, 64.21)),
    (INF, 0.69, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-36.503, 1.3996e-01, -8.5632e-02, 5.1973e-02, -2.5309e-02, 9.048e-03, -2.2443e-03, 3.5695e-04, -3.2342e-05, 1.2628e-06),
    3: (33.722, 1.875e-01, -8.2358e-02, 3.9575e-02, 1.8907e-02, -5.1856e-02, 4.554e-02, -2.0876e-02, 4.8562e-03, -4.5609e-04),
    4: (0.83177, 1.4072e-02, -7.644e-02, 2.8454e-01, -6.8277e-01, 9.9612e-01, -9.1124e-01, 5.0212e-01, -1.5212e-01, 1.9527e-02),
    5: (-90.0, -8.1077e-03, -1.7712e-02, 2.3153e-02, -3.2696e-02, -2.7489e-02, 1.0518e-01, -1.0015e-01, 4.2438e-02, -6.895e-03),
    6: (80.0, -2.9291e-02, -8.1872e-02, 1.8417e-01, -6.9344e-01, 1.6874e+00, -2.8978e+00, 3.2628e+00, -2.1646e+00, 6.3208e-01),
    7: (-3.4779, -2.158e-02, -2.2186e-01, 7.1701e-01, -2.155e+00, 4.3289e+00, -5.619e+00, 4.5165e+00, -2.0471e+00, 3.9878e-01),
    8: (5.3892, -1.4532e-01, 8.9258e-02, -1.9083e-01, 3.1825e-01, -4.3973e-01, 4.4631e-01, -2.8502e-01, 9.9032e-02, -1.4488e-02),
    9: (-23.625, -1.4036e-02, -3.0912e-02, 4.933e-02, -5.91e-02, 5.038e-02, -2.6616e-02, 8.2053e-03, -1.3465e-03, 9.0491e-05),
    10: (-1.5232, -2.7997e-02, 1.5425e-02, -3.793e-02, 5.9926e-02, -4.5485e-02, 1.9202e-02, -4.6331e-03, 5.9667e-04, -3.1749e-05),
    11: (-1.6479, 9.219e-02, -1.3516e-01, 1.1642e-01, -7.2099e-02, 3.1077e-02, -8.5763e-03, 1.4252e-03, -1.2976e-04, 4.9727e-06),
    12: (5.2806, -5.542e-02, 7.9241e-03, 1.7926e-03, -9.9099e-04, 2.0162e-04, -2.2977e-05, 1.5333e-06, -5.6088e-08, 8.7115e-10),
    13: (-5.232, -4.5714e-02, 1.4359e-02, -3.356e-03, 5.5595e-04, -6.3659e-05, 4.8026e-06, -2.2395e-07, 5.7884e-09, -6.298e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12032130B2/table-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
