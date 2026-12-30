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
    5: (-0.13082, 0.00339173, 0.0, -2.73359e-06, 6.23249e-09, -2.92059e-10, -3.70598e-13, 2.9472e-14, 6.71573e-16, 1.07603e-17),
    9: (-0.145031, 0.000152471, 0.0, 1.275e-06, -3.38225e-08, -5.54289e-10, -7.8147e-12, -8.70558e-14, 0.0, -6.64214e-18),
    10: (-0.214717, 0.00342646, 0.0, 1.74579e-06, 0.0, 1.44675e-10, 0.0, -8.01771e-13, 0.0, -4.26004e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.659, 8.33, 1.6968),  # 1
    (42.578, 3.23, None),
    (-67.819, 1.67, 1.84666),
    (52.381, 0.81, None),
    (76.727, 2.67, 1.492),  # 5
    (-575.91, 0.33, None),
    (111.667, 6.17, 1.72825),
    (-55.35, 21.79, None),
    (-14.943, 2.67, 1.492),
    (-20.16, 46.62, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-23")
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
