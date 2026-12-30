"""Camera lens, 4 elements, 1 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.5524, 0.64254, 2.4019, -36.405, 125.33),
    4: (-1.5595, 1.1983, 0.020452, -57.465, 434.56),
    8: (-1.7474, 0.98797, -13.241, 43.421, -121.55),
    9: (-1.7306, 1.8609, -20.026, 47.826, -65.347),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3086, 1.84666),  # 1
    (-3.2559, 0.3039, None),
    (-0.6308, 0.3647, 1.4902),
    (-0.7521, 0.3039, None),
    (INF, 0.1851, None),  # 5
    (-1.1089, 0.6171, 1.755),
    (-0.6427, 0.0386, None),
    (0.5487, 0.216, 1.4902),
    (0.4925, 0.65, None),
    (INF, 0.2, 1.5168),  # 10
    (INF, 0.003578, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6900948B2/embodiment-1")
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
