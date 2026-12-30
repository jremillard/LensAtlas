"""Camera lens, 4 elements, 100 mm, f/3.5. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    4: (-0.0575777, 3.46649e-06, 8.27024e-08, 3.32381e-09, -7.44056e-11, -6.86361e-12, -3.34095e-13, -1.19016e-14),
    8: (-0.0625895, -2.0491e-06, 9.26479e-07, -8.54902e-08, 6.90637e-10, 1.25207e-10, 2.56578e-12, -2.77941e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (25.805, 11.47, 1.6968),  # 1
    (48.261, 4.12, None),
    (-172.048, 2.35, 1.567),
    (23.684, 1.82, None),
    (35.44, 9.0, 1.492),  # 5
    (-57.97, 22.35, None),
    (-16.393, 5.88, 1.567),
    (-18.728, 47.14387, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4688903A/embodiment-18")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
print(json.dumps(out))
