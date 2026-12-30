"""Camera lens, 6 elements, 149.16 mm, f/4.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 3.381e-07, 1.417e-09, 1.181e-12, -1.203e-14),
    11: (0.0, 9.225e-08, 4.169e-10, 1.621e-13, 8.726e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (34.59, 10.72, 1.7725),  # 1
    (109.66, 3.09, None),
    (-158.8, 5.27, 1.72151),
    (32.75, 3.55, None),
    (260.16, 2.05, 1.58144),  # 5
    (38.41, 8.58, 1.8061),
    (-77.98, 4.21, None),
    (INF, 5.27, None),
    (-724.96, 5.68, 1.6727),
    (-40.82, 2.56, None),  # 10
    (-35.39, 3.16, 1.883),
    (-320.91, 89.52097, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4770508A/example-5")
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
