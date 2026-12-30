"""Wide-angle lens, 9 elements, 1 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.06852, 0.055871, -0.0046584, 0.00079567, 1.7362e-05),
    2: (0.0, 0.057345, -0.0021976, -0.00023895, -3.3313e-08),
    11: (0.0, -0.022042, 0.00048493, 1.8905e-05, 1.4778e-07),
    12: (0.0, 0.093418, 0.00045254, -3.3143e-05, -1.3049e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-8.19, 0.307, 1.50918),  # 1
    (-6.091, 0.108, None),
    (2.263, 0.184, 1.58913),
    (1.073, 0.528, None),
    (21.612, 0.153, 1.58144),  # 5
    (1.239, 1.223, None),
    (20.827, 0.134, 1.5168),
    (1.479, 0.48, 1.72342),
    (-2.881, 0.274, None),
    (INF, 0.825, None),  # 10
    (-2.363, 0.23, 1.50918),
    (-2.109, 0.088, None),
    (-3.68, 0.142, 1.84666),
    (2.051, 0.614, 1.48749),
    (-1.601, 0.178, None),  # 15
    (7.757, 0.596, 1.62041),
    (-1.927, 0.855, None),
    (INF, 2.109, 1.5168),
    (INF, 0.0004468982, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6160671A/embodiment-1")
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
