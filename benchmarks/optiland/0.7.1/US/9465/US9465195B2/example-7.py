"""Camera lens, 5 elements, 28.327 mm, f/3.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    5: (0.0, -0.000292965201, 0.000138468205, -0.000589198633, 0.000574438926, -0.000337660245, 0.000102593835, -1.50290921e-05, 7.25609481e-07),
    6: (0.0, -0.000451775607, 0.000909632033, -0.000922465329, 0.000383474684, -6.66733865e-05, -2.94453845e-06, 2.44745612e-06, -2.35201079e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.6773, 0.76, 1.761821),  # 1
    (8.7504, 2.1, 1.882997),
    (75.4363, 2.49, None),
    (INF, 4.0, None),
    (-8.015, 3.3, 1.6779),  # 5
    (-7.3995, 5.82, None),
    (-6.75, 0.85, 1.805181),
    (-12.7879, 1.06, None),
    (44.0757, 3.7, 1.882997),
    (-81.5114, 2.49, None),  # 10
    (INF, 2.8, 1.55),
    (INF, 5.451805, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9465195B2/example-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
