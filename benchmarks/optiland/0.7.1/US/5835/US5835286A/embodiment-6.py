"""Camera lens, 8 elements, 50.5 mm, f/1.46. Optiland 0.7.1.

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
    1: (0.0, -4.1318e-06, -2.772e-09, 4.692e-13, -1.3163e-15),
    4: (0.0, -7.9524e-07, 1.2992e-08, -5.0088e-11, 2.1119e-13),
    13: (0.0, -6.8955e-07, 3.525e-09, -3.3959e-11, 6.9315e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (62.4148, 1.8, 1.56138),  # 1
    (30.813, 0.1, None),
    (26.0954, 14.7864, 1.8044),
    (26.8226, 1.8765, None),
    (41.4971, 1.8, 1.801),  # 5
    (16.4341, 9.2949, 1.6779),
    (2305.3043, 1.998, None),
    (INF, 3.0729, None),
    (-84.1437, 1.8, 1.63636),
    (26.4346, 6.2612, 1.7725),  # 10
    (-1371.283, 0.1, None),
    (79.493, 6.0942, 1.788),
    (-49.8061, 22.2158, None),
    (-20.5542, 1.8, 1.48749),
    (-106.7565, 7.06, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835286A/embodiment-6")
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
out["bf"] = focus(lens)
print(json.dumps(out))
