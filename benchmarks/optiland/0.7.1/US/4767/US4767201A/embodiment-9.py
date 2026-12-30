"""Camera lens, 4 elements, 100 mm, f/4. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    4: (0.0, 0.000869939, 1.38421e-06, 2.8595e-09, 4.72626e-14, -3.15977e-17),
    6: (0.0, -0.000397745, 4.86804e-07, -2.78992e-09, -4.10665e-13, -4.31447e-17),
    8: (0.0, 0.00267076, 1.84476e-06, -9.06308e-10, 1.58951e-13, -6.0622e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.634, 6.47, 1.56883),  # 1
    (102.309, 3.23, None),
    (-76.314, 1.62, 1.80518),
    (80.929, 6.1, None),
    (75.546, 3.87, 1.60717),  # 5
    (-50.333, 20.52, None),
    (-17.2, 2.5, 1.63854),
    (-24.098, 48.39, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
