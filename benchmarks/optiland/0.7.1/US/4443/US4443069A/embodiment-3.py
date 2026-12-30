"""Camera lens, 4 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -5.3641e-06, -2.5468e-08, -3.1215e-11, -1.3379e-12),
    8: (0.0, -4.1879e-06, 1.8786e-09, -4.265e-11, 2.1403e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (26.9059, 9.7438, 1.6968),  # 1
    (64.3274, 2.3711, None),
    (-189.4474, 4.4269, 1.78472),
    (54.8003, 3.6036, None),
    (54.0337, 9.9157, 1.62606),  # 5
    (-94.7006, 15.4043, None),
    (-16.7465, 7.5505, 1.51118),
    (-27.7948, 45.23254, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4443069A/embodiment-3")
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
