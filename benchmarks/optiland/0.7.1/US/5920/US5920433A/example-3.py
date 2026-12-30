"""Camera lens, 11 elements, 21.072 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (4.07228, 2.43265e-06, -7.6832e-10, 3.22413e-13, -4.37802e-17),
    18: (-0.889069, -4.1711e-06, 5.93365e-10, -2.9039e-12, 2.55634e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (154.173, 4.0, 1.49171),  # 1
    (48.315, 13.78, None),
    (67.457, 3.2, 1.51633),
    (25.536, 8.28, None),
    (27.833, 3.0, 1.51633),  # 5
    (20.494, 15.9, None),
    (-133.512, 1.8, 1.51633),
    (133.509, 1.26, None),
    (42.447, 5.85, 1.84666),
    (-209.136, 7.5, None),  # 10
    (-66.939, 3.7, 1.834),
    (-37.683, 7.91, None),
    (-25.087, 2.2, 1.84666),
    (34.968, 14.3, 1.6968),
    (-34.971, 6.84, None),  # 15
    (54.229, 15.8, 1.60311),
    (-102.193, 9.64, None),
    (67.149, 13.5, 1.49171),
    (-54.806, 3.53, None),
    (-38.859, 3.2, 1.51633),  # 20
    (-82.721, 0.2, None),
    (INF, 4.9, 1.49),
    (INF, 16.254501, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5920433A/example-3")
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
