"""Camera lens, 10 elements, 100 mm, f/1.4. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -4.23969e-08, 7.11165e-12, -6.07905e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (162.59, 8.5, 1.618),  # 1
    (-673.59, 0.15, None),
    (86.84, 6.5, 1.713),
    (275.25, 0.15, None),
    (51.19, 14.6, 1.7725),  # 5
    (500.02, 2.2, 1.76182),
    (40.97, 10.21, None),
    (-164.82, 4.5, 1.84666),
    (-66.29, 2.0, 1.57957),
    (44.82, 22.23, None),  # 10
    (-45.08, 2.2, 1.80518),
    (-673.6, 9.0, 1.83481),
    (-59.23, 0.15, None),
    (-379.94, 5.1, 1.7725),
    (-74.49, 0.15, None),  # 15
    (58.79, 5.0, 1.618),
    (189.33, 46.000501, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4852984A/example-6")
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
