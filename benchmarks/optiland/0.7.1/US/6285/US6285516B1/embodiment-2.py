"""Camera lens, 6 elements, 7.95 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0138888, -0.003537228, -9.052967e-05, -1.53497e-05, 1.334824e-07),
    2: (-0.449021, 0.00052239, -6.805936e-05, -3.360619e-05, 2.238202e-06),
    6: (-1.4438793, 0.003399553, 0.0007021907, -7.749326e-05, -2.060855e-06),
    7: (-1.1080309, 0.002861609, 0.0002283381, 4.611875e-05, -7.525463e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-9.4169, 0.5, 1.64769),  # 1
    (4.0706, 0.41483, None),
    (6.6582, 1.81209, 1.83481),
    (-4.8288, 0.52751, None),
    (INF, 2.35381, None),  # 5
    (-5.6655, 1.27192, 1.8061),
    (-3.9231, 0.50109, None),
    (-4.8683, 0.5, 1.84666),
    (12.5212, 0.216, None),
    (21.8325, 2.96379, 1.83481),  # 10
    (-5.6529, 4.89364, None),
    (INF, 1.78, 1.5168),
    (INF, -0.04244332, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6285516B1/embodiment-2")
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
