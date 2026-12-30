"""Camera lens, 11 elements, 12.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.61  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-0.819, -4.5482e-05, -3.042e-07, -1.0248e-09),
    18: (0.0, 2.8776e-05, 1.2964e-08, -1.8297e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (27.1466, 2.0, 1.72916),  # 1
    (14.9781, 6.7472, None),
    (19.4345, 2.0, 1.72916),
    (13.9731, 2.7937, None),
    (16.9952, 2.0, 1.497),  # 5
    (10.6814, 11.90487, None),
    (35.043, 2.0, 1.72916),
    (10.2257, 6.7784, 1.72825),
    (-141.4052, 4.6624, None),
    (-42.6858, 4.009, 1.60311),  # 10
    (-10.1899, 1.4, 1.80518),
    (-30.3384, 2.87862, None),
    (INF, 8.48326, None),
    (-31.5466, 1.5, 1.801),
    (25.0509, 4.5966, 1.48749),  # 15
    (-31.4552, 0.15, None),
    (49.5784, 3.6959, 1.497),
    (-42.7447, 0.15, None),
    (-415.3378, 5.5499, 1.72916),
    (-22.6252, 30.0, None),  # 20
    (INF, 4.2, 1.51633),
    (INF, 2.4997, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7215481B2/example-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[19:-1])
print(json.dumps(out))
