"""US10712535B2/embodiment-1: miniature camera lens, 6 elements, 4.136 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.136 / 2.2
HALF_FIELD = 43.11

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.16, None),  # 1: stop
    (2.089, 0.429, (1.5163, 64.14)),
    (11.438, 0.04, None),
    (4.067, 0.25, (1.8081, 22.76)),
    (3.316, 0.37, None),  # 5
    (-3.909, 0.23, (1.6713, 19.24)),
    (-11.963, 0.073, None),
    (5.989, 0.531, (1.5352, 56.09)),
    (-14.47, 0.67, None),
    (10.836, 0.62, (1.5352, 56.09)),  # 10
    (-2.218, 0.851, None),
    (-1.542, 0.31, (1.5352, 56.09)),
    (6.764, 0.139, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.06427, 1.2132e-02, 1.1934e-02, -1.0758e-02, 1.6482e-02, -3.9866e-03, -5.4048e-04, 3.2981e-03),
    3: (-41.245, 1.017e-02, -3.7867e-03, 2.0505e-02, 6.4367e-03, -3.4677e-03, 2.9634e-03, 3.6551e-03),
    4: (-12.807, -2.5383e-02, -1.4178e-02, 1.4452e-02, 1.3277e-02, 2.2021e-03, -2.7806e-03, -3.6353e-03),
    5: (-1.2209, -6.4986e-02, -1.1067e-02, -3.7181e-03, 1.1728e-03, 7.1279e-03, 5.321e-03, -8.4249e-03),
    6: (10.106, -2.2024e-02, -4.2429e-03, -2.2381e-02, 3.0529e-03, -2.2021e-04, -2.3386e-03, 8.0841e-03),
    7: (66.219, -3.584e-02, 4.3772e-02, 1.7455e-02, -1.8656e-02, 1.4991e-03, -3.1869e-03, 2.6377e-03),
    8: (-1.1837, -9.9828e-02, 5.2989e-02, -2.435e-03, -2.7613e-03, -1.6608e-04, -2.0199e-04, 3.1148e-04),
    9: (37.02, -7.1583e-02, -5.8178e-03, -1.4947e-03, 3.3874e-03, -3.985e-04, 1.6265e-04, 2.8184e-04),
    10: (17.625, -2.3192e-02, 2.8125e-03, -3.4814e-03, 2.1779e-04, 1.6643e-06, 6.0894e-06, 5.986e-07),
    11: (-0.33957, 3.22e-02, 4.9458e-03, -1.9474e-03, 2.7145e-04, -1.581e-06, -3.0521e-07, -2.435e-07),
    12: (-2.8119, -4.098e-02, 8.1668e-03, 1.7255e-04, -6.4327e-05, -6.7e-06, 1.2015e-06, -4.7425e-08),
    13: (3.6108, -2.849e-02, 3.0479e-03, -2.7082e-04, 6.516e-06, -4.3401e-06, 8.2532e-07, -4.5183e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10712535B2/embodiment-1")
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
