"""Camera lens, 6 elements, 50.03 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, -4.67639e-05, -1.12292e-06, 2.49541e-08, -3.78123e-10, 2.13795e-12),
    10: (0.0, -2.36398e-05, -6.45466e-07, 9.49554e-09, -9.59556e-11, 3.62348e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (26.907, 4.7, 1.90525),  # 1
    (69.548, 0.2, None),
    (17.472, 6.7, 1.6968),
    (76.318, 1.0, 1.80518),
    (11.232, 5.07, None),  # 5
    (INF, 6.83, None),
    (-20.163, 1.0, 1.6727),
    (-40.59, 1.2, None),
    (-25.73, 3.0, 1.5311),
    (-23.3, 0.5, None),  # 10
    (657.387, 5.8, 1.7725),
    (-27.082, 24.520922, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11835692B2/example-2")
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
