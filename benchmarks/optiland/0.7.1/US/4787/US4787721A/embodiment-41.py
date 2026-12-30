"""Camera lens, 6 elements, 100 mm, f/1.9. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 4.1341e-07, 2.7864e-11, 1.9222e-13, -1.5786e-16, 4.3709e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (65.0, 6.0, 1.4914),  # 1
    (60.0, 1.5, None),
    (47.666, 10.76, 1.7425),
    (150.973, 5.0, None),
    (-153.917, 4.51, 1.75),  # 5
    (174.31, 14.2, None),
    (78.394, 9.08, 1.6968),
    (-129.332, 29.7, None),
    (-29.475, 4.5, 1.54072),
    (-116.459, 0.5, None),  # 10
    (-190.342, 8.34, 1.7725),
    (-97.378, 24.855373, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-41")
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
