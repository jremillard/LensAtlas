"""Zoom lens with a converter lens near the diaphragm, 30 mm f/8. Optiland 0.7.1.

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
    11: (-309.392, 6.69003e-05, -1.54947e-06, -3.78515e-07, 1.75584e-08),
    12: (78.388, 0.000102329, -7.14835e-06, 3.64454e-08, 4.87204e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.281, 2.38, 1.56732),  # 1
    (59.527, 1.47, None),
    (-22.688, 2.99, 1.835),
    (10.85, 9.0, 1.63854),
    (-27.173, 0.1, None),  # 5
    (31.164, 3.83, 1.48749),
    (-21.004, 1.0, None),
    (INF, 1.0, None),
    (77.291, 3.0, 1.497),
    (-31.18, 0.17, None),  # 10
    (-92.441, 1.54, 1.69493),
    (69.761, 7.33, None),
    (-35.612, 2.85, 1.58144),
    (-15.663, 2.7, None),
    (-14.677, 1.5, 1.7725),  # 15
    (-88.065, 3.31, None),
    (-13.779, 1.5, 1.48749),
    (-35.118, 4.517112, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5481404A/table-2")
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
