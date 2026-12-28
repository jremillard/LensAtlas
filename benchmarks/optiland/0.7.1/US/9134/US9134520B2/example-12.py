"""US9134520B2/example-12: microscope objective, 5 elements, 20.015 mm, NA 0.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 10.0075

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    6: (0.0, 4.16667e-08, -1.32746e-13, 2.17799e-16, 1.31199e-18, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-10.14, 2.65, 1.51823),  # 1
    (180.667, 3.3, 1.56883),
    (-13.519, 14.9, None),
    (INF, 1.5, 1.5168),
    (INF, 0.2, 1.5276),  # 5
    (INF, 0.0, 10001.0),
    (INF, 0.2, 1.5569),
    (INF, 1.5, 1.5168),
    (INF, 0.3, None),
    (39.626, 4.5, 1.60311),  # 10
    (-40.984, 0.75, None),
    (15.779, 3.05, 1.603),
    (-36.02, 9.7, 1.80384),
    (20.0, 11.6, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US9134520B2/example-12")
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
out["fg1"] = value(build(ROWS[9:14], first=10).paraxial.f2())
out["fg2"] = value(build(ROWS[3:9], first=4).paraxial.f2())
out["fg3"] = value(build(ROWS[0:3]).paraxial.f2())
print(json.dumps(out))
