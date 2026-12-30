"""Camera lens, 5 elements, 100 mm, f/1.9. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -1.2547e-06, 1.8468e-10, -3.1085e-13, -1.4772e-16, 4.4654e-20),
    9: (0.0, 8.6954e-07, -6.7422e-09, 2.7903e-11, -4.4825e-14, 3.2917e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (46.536, 9.71, 1.7725),  # 1
    (103.323, 6.5, None),
    (-96.792, 4.5, 1.75),
    (300.324, 10.34, None),
    (91.674, 11.0, 1.713),  # 5
    (-104.28, 0.5, None),
    (401.247, 5.0, 1.4914),
    (690.441, 30.0, None),
    (-29.424, 5.6, 1.4914),
    (-68.969, 29.4341, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-17")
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
