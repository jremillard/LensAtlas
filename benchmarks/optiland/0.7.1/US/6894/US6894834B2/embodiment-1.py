"""Extreme ultraviolet lens with 4 pierced mirrors, 100 times smaller, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.85  # no value depends on it
DISTANCE = 1684.0346  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.721125, -1.13241e-06, -7.44173e-10, -1.20959e-13, 1.82841e-16, 5.01736e-33, 2.59205e-34),
    2: (0.37472, -1.34649e-07, -2.20696e-11, -3.8707e-15, -5.51394e-19, -7.6182e-23, -4.74274e-26),
    3: (-8.138119, 3.08966e-10, 8.8305e-14, 1.52159e-20, 1.03323e-23, -8.43173e-29, 2.01064e-33),
    4: (1.243485, 4.66665e-10, -4.05558e-15, 4.03013e-20, -5.9469e-25, 6.74937e-30, -3.83976e-35),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (61.269179, -68.8152, "mirror"),  # 1
    (80.043608, 344.7808, "mirror"),
    (-612.63999, -204.7447, "mirror"),
    (454.30798, 244.7445, "mirror"),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6894834B2/embodiment-1")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
