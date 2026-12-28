"""US9134520B2/example-9: microscope objective, 11 elements, 4.014 mm, NA 0.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.6126

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    10: (0.0, 6.24941e-08, -1.04769e-13, 1.68555e-16, 1.96387e-19, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-5.911, 1.85, 1.603),  # 1
    (4.55, 1.8, 1.80518),
    (14.824, 12.5, None),
    (-28.782, 1.0, 1.717),
    (14.111, 6.0, 1.49782),  # 5
    (-7.25, 1.5, 1.67003),
    (-15.092, 0.3, None),
    (INF, 1.5, 1.5168),
    (INF, 0.2, 1.5276),
    (INF, 0.0, 10001.0),  # 10
    (INF, 0.2, 1.5569),
    (INF, 1.0, 1.5168),
    (INF, 0.3, None),
    (200.0, 4.5, 1.603),
    (-26.032, 1.0, 1.64769),  # 15
    (19.42, 5.2, 1.603),
    (-30.223, 0.2, None),
    (39.899, 1.2, 1.62004),
    (24.538, 3.5, 1.603),
    (-71.472, 0.2, None),  # 20
    (17.39, 3.0, 1.8044),
    (57.3, 17.83, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US9134520B2/example-9")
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
out["fg1"] = value(build(ROWS[17:22], first=18).paraxial.f2())
out["fg2"] = value(build(ROWS[3:17], first=4).paraxial.f2())
out["fg3"] = value(build(ROWS[0:3]).paraxial.f2())
print(json.dumps(out))
