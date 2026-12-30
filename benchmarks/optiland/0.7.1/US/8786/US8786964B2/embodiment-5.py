"""Miniature camera lens, 3 elements, 2.14 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.42473, -0.20496, 2.1503, -17.662, 22.628, -19.257, -1.2755e-06, 0.0),
    3: (-30.0, -0.79667, -6.0912, 87.562, -249.11, -270.66, 1.697e-06, 0.0),
    4: (1.1896, -0.66702, 10.27, -48.091, 416.58, -1520.6, -9.282e-07, 0.0),
    5: (-1.0, 0.43515, 3.9313, 2.7115, 40.83, -114.75, 1.4162e-06, 0.0),
    6: (-1.0, -0.91762, -3.0202, 13.961, -12.014, -129.3, 5.692, 716.13),
    7: (-1.7997, -0.51024, 0.27337, -0.28671, 0.17003, 0.067191, -0.43943, 0.26438),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.077, None),  # 1
    (0.744, 0.373, 1.544),
    (-5.064, 0.047, None),
    (-1.949, 0.24, 1.64),
    (43.745, 0.399, None),  # 5
    (-18.07, 0.635, 1.535),
    (1.998, 0.2, None),
    (INF, 0.2, 1.517),
    (INF, 0.257, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8786964B2/embodiment-5")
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
