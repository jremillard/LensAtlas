"""Camera lens, 10 elements, 5.5 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.6612e-05, -4.6602e-08, 4.186e-11, 1.4065e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (61.122, 2.0, 1.72),  # 1
    (15.0209, 8.48, None),
    (724.102, 2.94, 1.80518),
    (-57.173, 0.15, None),
    (23.509, 0.81, 1.72),  # 5
    (8.0181, 5.0, None),
    (86.903, 16.0, 1.80518),
    (-19.292, 0.5, None),
    (-13.368, 1.0, 1.62041),
    (-16.674, 0.61, None),  # 10
    (-10.9555, 1.0, 1.62041),
    (-13.595, 1.04, None),
    (72.221, 5.62, 1.7725),
    (-16.881, 2.2, 1.84666),
    (18.337, 0.71, None),  # 15
    (53.719, 3.88, 1.64),
    (-14.766, 0.15, None),
    (19.712, 2.15, 1.6516),
    (-35.597, 14.97, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4111558A/example-2")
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
