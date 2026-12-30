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
    6: (0.0466658, 0.000994571, 0.0, 3.90452e-06, 2.85712e-08, -1.57715e-10, 2.47038e-12, 8.06277e-14, 1.45368e-15, 2.14475e-17),
    9: (0.00137436, -4.31652e-06, 0.0, 8.26933e-10, 1.23673e-11, 2.13704e-13, 3.51398e-15, 5.25111e-17, 0.0, 9.19426e-21),
    10: (0.0969262, 0.00257038, 0.0, 5.02112e-07, 2.69935e-08, -4.21703e-10, -7.62587e-12, -1.41752e-12, 0.0, -6.48079e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.161, 8.33, 1.62041),  # 1
    (55.286, 3.23, None),
    (-72.62, 1.67, 1.84666),
    (48.792, 0.81, None),
    (56.205, 2.67, 1.492),  # 5
    (102.794, 0.33, None),
    (60.098, 6.17, 1.69895),
    (-50.252, 21.84, None),
    (-16.068, 2.67, 1.492),
    (-22.965, 46.3, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-24")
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
