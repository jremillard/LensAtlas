"""Projection lens for a television tube, 161.5 mm, F/1.36. Optiland 0.7.1.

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
    1: (1.326, -4.807e-08, 1.293e-12, -4.013e-16, 2.201e-20),
    4: (-5.183, 4.615e-08, 8.841e-13, -5.635e-16, 4.264e-20),
    5: (-5.599, -1.975e-06, 5.394e-10, -1.015e-13, 6.804e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (295.91, 12.4, 1.492),  # 1
    (INF, 157.8, None),
    (124.43, 26.77, 1.492),
    (-247.76, 119.0, None),
    (-65.61, 2.0, 1.492),  # 5
    (INF, 0.02, None),
    (INF, 10.0, 1.522),
    (INF, 0.0, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4348081A/table-9")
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
