"""Retrofocus wide-angle lens, 11 elements, 17.3 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.87  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.51989e-05, 2.25528e-08, -2.51574e-11, 3.21205e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (35.43, 2.5, 1.6968),  # 1
    (17.531, 6.8, None),
    (35.8, 5.3, 1.493),
    (36.5, 0.15, None),
    (21.591, 1.5, 1.6968),  # 5
    (10.2174, 6.0, None),
    (300.0, 8.0, 1.60342),
    (-46.177, 1.5, None),
    (124.799, 7.0, 1.60342),
    (-14.3706, 1.1, None),  # 10
    (-13.0615, 1.0, 1.6968),
    (-36.637, 2.3, None),
    (67.788, 3.7, 1.6968),
    (-129.82, 1.0, 1.66672),
    (55.651, 1.2, None),  # 15
    (-51.303, 1.0, 1.92286),
    (29.3603, 4.5, 1.48749),
    (-15.9063, 0.15, None),
    (-340.986, 3.2, 1.7725),
    (-23.448, 36.2, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4310222A/embodiment-8")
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
