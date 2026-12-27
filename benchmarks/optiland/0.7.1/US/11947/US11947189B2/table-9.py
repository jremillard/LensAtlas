"""US11947189B2/table-9: miniature camera lens, 9 elements, 5.465 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.465 / 1.9
HALF_FIELD = 38.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.082, None),  # 1: stop
    (14.073, 0.31, (1.5444, 55.82)),
    (1.535, 0.073, None),
    (1.284, 0.478, (1.5444, 55.82)),
    (6.062, 0.07, None),  # 5
    (3.915, 0.455, (1.64, 23.54)),
    (2.755, 0.075, None),
    (4.084, 0.549, (1.5444, 55.82)),
    (-36.076, 0.461, None),
    (26.493, 0.599, (1.5444, 55.82)),  # 10
    (-126.75, 0.04, None),
    (2.449, 0.251, (1.5444, 55.82)),
    (2.907, 0.62, None),
    (-3.236, 0.22, (1.64, 23.54)),
    (-4.821, 0.035, None),  # 15
    (2.325, 0.802, (1.5444, 55.82)),
    (4.606, 0.891, None),
    (11.349, 0.434, (1.5346, 55.69)),
    (2.573, 0.72, None),
    (INF, 0.21, (1.5168, 64.17)),  # 20
    (INF, 0.355, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-14.437, -1.0417e-02, 5.8612e-03, 4.6075e-03, -2.3403e-03, 4.0498e-04, -3.7993e-05, 1.1473e-06),
    3: (-12.929, -5.0233e-02, 6.6317e-03, 1.3639e-02, -2.2741e-04, -1.4447e-03, -2.7695e-04, 7.8671e-05),
    4: (-5.839, -3.9022e-02, 5.3659e-03, -2.3204e-03, -4.9805e-04, 4.2215e-04, 2.3169e-04, -1.8952e-04),
    5: (-439.53, -3.1552e-02, 3.5628e-02, -3.3957e-02, 1.1131e-02, -1.2091e-03, 3.721e-05, 5.7811e-05),
    6: (-141.91, -5.0979e-02, 5.1392e-02, -3.1216e-02, 8.1275e-03, -1.6034e-03, 8.1993e-04, -1.7387e-04),
    7: (-32.26, -2.7323e-03, -1.7626e-02, 2.5125e-02, -1.6256e-02, 4.2168e-03, 5.9801e-05, -1.3942e-04),
    8: (-81.246, 1.1705e-03, -6.6222e-03, 7.3191e-03, -3.5783e-03, -7.7438e-05, 6.1966e-04, -1.1699e-04),
    9: (410.23, -1.9403e-02, 5.5594e-03, -5.6395e-03, 1.0934e-03, -2.6373e-06, -1.5561e-04, 6.8801e-05),
    10: (160.14, -1.0367e-03, 3.306e-04, 1.1948e-03, -1.6438e-03, 2.5399e-05, 2.0915e-04, -3.3394e-05),
    11: (-1000.3, -3.9637e-02, 5.8486e-03, -8.435e-04, -2.8643e-04, -9.2298e-06, 2.3966e-05, 2.0091e-06),
    12: (-29.395, -3.8287e-03, -1.6461e-02, 2.4508e-04, 4.8622e-04, 2.2806e-06, 2.9823e-05, -3.3258e-06),
    13: (-41.037, -3.5085e-02, 1.6594e-02, -8.1392e-03, -3.1877e-03, 3.6392e-03, -1.0438e-03, 1.0525e-04),
    14: (0.55971, -3.4933e-03, 2.9864e-02, -2.4967e-02, 1.0335e-02, -1.9942e-03, 1.3118e-04, 4.8282e-07),
    15: (-14.64, -3.3054e-02, 3.1539e-02, -1.7682e-02, 5.7727e-03, -9.1728e-04, 5.9724e-05, -7.2411e-07),
    16: (-6.2524, -2.7802e-02, 9.7403e-03, -5.5067e-03, 1.3143e-03, -2.0229e-04, 1.5582e-05, 3.6933e-08),
    17: (-5.4349, -1.2169e-02, 3.107e-03, -1.4963e-03, 2.8012e-04, -2.1186e-05, 3.9862e-07, 1.3658e-08),
    18: (2.1772, -9.7767e-02, 2.4528e-02, -3.4658e-03, 3.5169e-04, -2.6142e-05, 1.2118e-06, -2.4799e-08),
    19: (-4.951, -6.9806e-02, 2.083e-02, -4.3819e-03, 5.9335e-04, -4.8329e-05, 2.1261e-06, -3.8466e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11947189B2/table-9")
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
