"""Infrared f-theta lens for drilling circuit boards, 100 mm, f/4, 10.6 µm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.994, -4.383e-08, 2.335e-10, -3.533e-13, 1.202e-16),
    3: (-5.649, -4.14e-07, 9.64e-11, 3.347e-13, -1.385e-16),
    6: (-0.909, 1.329e-07, -9.518e-11, 3.095e-14, -4.77e-18),
    7: (-0.285, -2.098e-07, 1.719e-11, 4.429e-15, -1.408e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (120.118, 15.7, 2.403),  # 1
    (INF, 14.6, None),
    (-58.739, 4.1, 2.403),
    (194.437, 11.1, None),
    (INF, 13.6, 2.403),  # 5
    (-91.244, 2.1, None),
    (190.869, 9.3, 2.403),
    (INF, 91.771, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6324015B1/embodiment-6")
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
