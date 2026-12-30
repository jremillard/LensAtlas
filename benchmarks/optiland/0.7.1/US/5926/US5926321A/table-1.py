"""Eyepiece, 6 elements, 20.34 mm, f/3.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (3.441909, -3.180804e-06, 1.753093e-07, -7.02822e-12, -1.691404e-12),
    6: (-111184.3, -1.82769e-05, 5.589404e-08, 2.608762e-10, -1.370104e-12),
    7: (290.0141, 7.884213e-05, 1.215767e-07, -1.897368e-09, 2.423454e-12),
    8: (-1.460662, 0.0001203769, 3.057535e-08, -1.494202e-09, 1.6902e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 10.39113, None),  # 1
    (-208.7158, 1.199669, 1.84666),
    (-118.2313, 5.233134, 1.883),
    (-26.51666, 0.2989844, None),
    (-75.38358, 1.16401, 1.92286),  # 5
    (-942.2735, 0.2999439, None),
    (355.1, 1.400586, 1.8155),
    (-51.31939, 0.2978106, None),
    (29.42538, 14.87237, 1.88067),
    (-49.11078, 2.006771, 1.9525),  # 10
    (24.54793, 7.880092, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5926321A/table-1")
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
