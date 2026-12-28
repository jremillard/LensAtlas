"""US7848027B2/example-2: microscope objective, 9 elements, 10 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    6: (0.0, 3.87597e-08, -2.81455e-14, 7.25117e-16, 1.14725e-18, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-11.065, 1.0, 1.717),  # 1
    (9.928, 3.02, 1.785),
    (369.424, 8.7, None),
    (INF, 2.0, 1.517),
    (INF, 0.2, 1.528),  # 5
    (INF, 0.0, 10001.0),
    (INF, 0.2, 1.557),
    (INF, 2.0, 1.517),
    (INF, 3.0, None),
    (-1988.395, 1.21, 1.717),  # 10
    (48.109, 5.5, 1.498),
    (-18.485, 1.0, None),
    (52.955, 5.5, 1.498),
    (-17.807, 1.19, 1.757),
    (-75.78, 0.2, None),  # 15
    (32.74, 3.31, 1.603),
    (164.215, 0.21, None),
    (16.983, 4.8, 1.835),
    (INF, 1.94, 1.72),
    (26.11, 16.2, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US7848027B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
            is_stop=i == min(STOP, len(rows)),
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
