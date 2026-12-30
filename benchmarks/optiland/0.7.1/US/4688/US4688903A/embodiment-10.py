"""Camera lens, 4 elements, 100 mm, f/3.5. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    3: (-0.018871500000000003, -7.59623e-07, 7.00775e-08, -2.91667e-09, -7.563669999999999e-11, 2.63583e-13, 1.0005999999999999e-13, 4.13704e-15),
    8: (-0.188774, -3.1318599999999998e-06, 7.53868e-07, -7.92214e-08, 7.05623e-10, 1.23128e-10, 1.95651e-12, -3.15609e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (29.056, 10.59, 1.6968),  # 1
    (64.537, 3.53, None),
    (-87.13, 2.35, 1.567),
    (32.677, 3.55, None),
    (43.107, 5.0, 1.492),  # 5
    (-50.395, 21.44, None),
    (-16.768, 5.82, 1.567),
    (-20.594, 52.405712, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4688903A/embodiment-10")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
print(json.dumps(out))
