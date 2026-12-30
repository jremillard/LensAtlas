"""Camera lens, 5 elements, 100 mm, f/1.7. Optiland 0.7.1.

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
    7: (0.0, -4.1966266e-07, 4.5895292e-10, 3.267012e-12, 5.326831e-14, -1.6066657e-16),
    8: (0.0, 1.0863225e-07, -4.6792523e-09, 3.1562336e-11, -5.7665068e-14, 2.2712799e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (59.642, 8.8, 1.807),  # 1
    (283.016, 0.31, None),
    (40.743, 7.64, 1.7725),
    (55.628, 3.9, None),
    (157.384, 2.0, 1.75),  # 5
    (28.545, 20.85, None),
    (-27.39, 5.54, 1.5916),
    (-35.937, 0.31, None),
    (433.253, 9.5, 1.6583),
    (-48.876, 71.70093, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4671626A/embodiment-21")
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
