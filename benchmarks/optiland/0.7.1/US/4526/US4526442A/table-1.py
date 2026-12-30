"""Projection television lens 116.5 mm f/1.0 with three plastic lenses and room for a mirror. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.326, -1.316e-07, 8.734e-12, -2.91e-15, 1.959e-19),
    4: (-5.183, 3.056e-07, 6.813e-11, -4.657e-14, 8.216e-18),
    5: (-5.599, -6.24e-06, 1.576e-09, 3.861e-13, -4.809e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (201.04, 16.0, 1.492),  # 1
    (-6569.5, 114.0, None),
    (68.36, 32.5, 1.492),
    (-198.13, 57.58, None),
    (-43.66, 3.0, 1.492),  # 5
    (-5397.88, 0.2641114, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4526442A/table-1")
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
