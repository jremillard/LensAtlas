"""Document scanner lens, 6 elements, 26.319 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 281.99  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -8.71348e-05, -2.9716e-10, -9.69017e-08, 1.65982e-09),
    12: (0.0, -6.86305e-05, 2.14873e-07, -6.35582e-10, 1.04937e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.614, 2.882, 1.6779),  # 1
    (-21.393, 1.5, 1.6541),
    (10.964, 0.248, None),
    (INF, 1.5, None),
    (-40.0, 2.287, 1.6541),  # 5
    (-747.318, 0.2, None),
    (26.343, 4.377, 1.618),
    (-12.121, 4.0, None),
    (-10.099, 1.5, 1.6141),
    (-20.341, 14.332, None),  # 10
    (-15.95, 2.173, 1.5286),
    (-200.0, 1.698, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8885232B2/embodiment-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
