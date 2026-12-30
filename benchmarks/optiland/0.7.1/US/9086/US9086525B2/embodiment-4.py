"""Camera lens, 6 elements, 26.1 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.18356e-05, -7.05306e-08, 0.0, 0.0),
    10: (0.0, 3.82341e-05, 2.118e-07, -1.03464e-09, 3.68428e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-23.106, 1.0, 1.68893),  # 1
    (38.954, 0.1, None),
    (19.4, 2.49, 1.883),
    (-25.409, 0.8, None),
    (INF, 4.02, None),  # 5
    (-10.106, 0.8, 1.69895),
    (40.833, 3.15, 1.83481),
    (-14.427, 0.1, None),
    (-30.482, 2.0, 1.7433),
    (-18.907, 14.76, None),  # 10
    (-13.992, 1.2, 1.58144),
    (-24.992, 4.603, None),
    (INF, 1.3, 1.5168),
    (INF, 0.499576, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9086525B2/embodiment-4")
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
