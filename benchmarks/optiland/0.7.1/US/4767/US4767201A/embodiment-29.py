"""Camera lens, 5 elements, 100 mm, f/4. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    5: (-0.160557, 0.000679397, 0.0, -4.51173e-06, -1.2566e-08, -5.59313e-10, -6.06844e-12, 1.44023e-14, -3.69172e-16, 1.06361e-17),
    9: (-0.154524, -0.000447392, 0.0, 8.20886e-08, -1.90565e-08, 6.15469e-10, -6.65566e-12, 2.95039e-13, 0.0, 4.9806e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.783, 7.5, 1.64),  # 1
    (43.796, 3.23, None),
    (-69.326, 1.67, 1.84666),
    (60.513, 0.81, None),
    (88.007, 3.23, 1.492),  # 5
    (462.164, 0.33, None),
    (63.419, 6.55, 1.6727),
    (-51.648, 21.9, None),
    (-15.469, 2.67, 1.492),
    (-26.165, 45.99, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-29")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
