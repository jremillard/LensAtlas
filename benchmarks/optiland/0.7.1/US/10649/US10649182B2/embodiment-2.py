"""US10649182B2/embodiment-2: miniature camera lens, 6 elements, 3.355 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.355 / 2.2
HALF_FIELD = 41.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.02, None),  # 1: stop
    (3.448, 0.202, (1.6713, 19.24)),
    (1.289, 0.043, None),
    (1.695, 0.241, (1.6713, 19.24)),
    (4.683, 0.027, None),  # 5
    (1.646, 0.6, (1.5445, 55.99)),
    (-209.948, 0.567, None),
    (-4.396, 0.32, (1.788, 47.37)),
    (-2.374, 0.347, None),
    (-0.759, 0.226, (1.6613, 20.37)),  # 10
    (-1.124, 0.03, None),
    (1.463, 0.933, (1.5352, 56.09)),
    (1.317, 0.858, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-81.483, -1.7097e-01, 2.8324e-01, -1.9254e-01, -6.2455e-02, 1.1742e-01, 2.5528e-01, -3.1142e-01),
    3: (-8.8424, -3.2388e-01, 2.1499e-01, 1.8867e-01, -2.6357e-01, -5.7718e-02, 9.3302e-02, -3.6985e-02),
    4: (2.015, -2.9079e-01, 4.3544e-02, -2.9948e-02, -5.4643e-02, -1.2863e-01, -2.4509e-01, 2.1166e-01),
    5: (-101.52, 1.8375e-01, 2.0971e-02, -3.6467e-01, 8.5309e-02, 2.446e-01, -1.7198e-01, 6.0681e-02),
    6: (1.2478, -1.3296e-01, 1.4548e-01, -2.6034e-01, 1.769e-02, 2.3298e-01, -2.041e-01, 3.1703e-02),
    7: (-119.98, -7.7105e-02, -2.7119e-02, -1.6336e-02, -4.0815e-02, 7.1655e-02, -4.1553e-02, 1.9249e-03),
    8: (-6.8391, -1.1752e-01, -3.308e-02, 3.8503e-04, -1.7965e-03, 4.5743e-02, 4.6712e-02, -5.1056e-02),
    9: (3.1274, -8.3456e-02, 2.3282e-02, -5.7869e-03, 3.8732e-03, 4.7899e-02, 3.0838e-02, -3.2472e-02),
    10: (-4.6835, -1.6091e-01, 1.6962e-02, -3.4032e-02, 2.1874e-02, 3.4559e-02, -3.1624e-03, -1.8257e-02),
    11: (-5.1347, -4.8013e-02, -1.1712e-02, 1.2356e-02, 4.1954e-03, 1.5297e-03, 8.1124e-04, -6.0205e-04),
    12: (-13.457, -1.1972e-01, 2.0945e-02, 1.7088e-03, 8.8861e-06, -8.5235e-05, -2.425e-05, 4.6872e-06),
    13: (-5.1889, -5.8696e-02, 1.5041e-02, -2.8474e-03, 2.4728e-04, 2.0858e-07, -1.6807e-06, 8.0208e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10649182B2/embodiment-2")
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
