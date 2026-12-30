"""Camera lens, 9 elements, 10.15 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (26.999618, -0.0002412, 4.838e-05, -7.961e-07, 0.0, 0.0, 0.0),
    4: (-1.887399, -0.0001927, 4.702e-05, -1.24e-06, 0.0, 0.0, 0.0),
    7: (-0.17031, -0.0001399, -2.557e-05, -8.14e-06, 1.767e-07, -5.874e-08, 0.0),
    8: (-99.0, 0.0001876, 6.943e-06, 2.67e-06, -7.669e-07, 3.859e-08, 0.0),
    9: (0.0, -0.0005869, 2.211e-05, 1.031e-05, 0.0, 0.0, 0.0),
    10: (-99.0, -0.0009592, -0.0001421, 0.0, 0.0, 0.0, 0.0),
    13: (40.558455, 0.001223, -0.0002212, -3.845e-07, 0.0, 0.0, 0.0),
    14: (-7.682722, 0.002432, 1.503e-06, 1.328e-05, 0.0, 0.0, 0.0),
    15: (-14.45329, 0.004962, -0.0003213, 6.607e-05, -6.665e-07, 0.0, 0.0),
    16: (-11.43108, -0.0006733, 0.0001026, -0.0001155, 3.503e-05, 0.0, 0.0),
    17: (-26.48213, -0.02899, 0.002019, -0.0002097, 0.0001174, -9.543e-06, 0.0),
    18: (-99.0, -0.01379, -0.0006785, 0.001171, -0.0003024, 4.149e-05, -2.361e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 7.2, 1.717),  # 1
    (INF, 2.5, None),
    (-23.862, 0.62, 1.544),
    (10.398, 0.22, None),
    (8.329, 0.806, 1.846),  # 5
    (10.854, 7.538, None),
    (4.88593, 1.48, 1.497),
    (-235.19999, 0.1, None),
    (11.80583, 0.876, 1.544),
    (78.42016, 1.0, None),  # 10
    (-9.97067, 0.58, 1.846),
    (112.52125, 0.22, None),
    (26.14151, 1.0, 1.535),
    (-8.30748, 3.6, None),
    (-6.14597, 1.051, 1.66),  # 15
    (-4.307, 0.48, None),
    (-7.16836, 0.58, 1.535),
    (9.06035, 3.033, None),
    (INF, 0.21, 1.516),
    (INF, 0.357, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12416787B2/table-29")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
