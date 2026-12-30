"""Camera lens, 13 elements, 1 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-1.0, 0.033887542, 0.00070454329, 0.00025439721),
    21: (-1.0, 0.11753, -0.010769779, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.42199, 0.104456, 1.62299),  # 1
    (1.3332, 0.415587, None),
    (8.84707, 0.124974, 1.62299),
    (1.9242, 0.269348, None),
    (-14.22209, 0.211897, 1.71736),  # 5
    (-2.47531, 0.011192, None),
    (3.11656, 0.090653, 1.744),
    (1.21412, 0.562944, None),
    (-1.06668, 0.111544, 1.7618),
    (-1.38211, 0.003731, None),  # 10
    (5.66302, 0.393949, 1.6779),
    (-1.76505, 0.007088, None),
    (1.46325, 0.503628, 1.744),
    (5.66302, 0.18541, 1.62004),
    (1.30473, 0.520789, None),  # 15
    (-8.11401, 0.253306, 1.63854),
    (-2.28707, 0.133182, 1.80518),
    (1.38211, 0.207047, 1.58913),
    (11.79684, 0.003731, None),
    (2.4933, 0.176456, 1.78831),  # 20
    (17.30998, 0.017907, None),
    (6.82834, 0.239503, 1.78831),
    (-1.65421, 1.37384, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025169A/example-15")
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
