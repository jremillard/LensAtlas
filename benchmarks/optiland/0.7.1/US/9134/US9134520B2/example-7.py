"""US9134520B2/example-7: microscope objective, 12 elements, 4.005 mm, NA 0.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.6045

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    10: (0.0, 2.12762e-08, -6.05843e-14, 1.82066e-16, 1.96429e-19, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-5.751, 0.8, 1.603),  # 1
    (4.45, 1.7, 1.8081),
    (12.687, 12.9, None),
    (-35.143, 1.0, 1.7495),
    (16.966, 6.0, 1.43385),  # 5
    (-7.271, 1.5, 1.62374),
    (-13.584, 0.2, None),
    (46.301, 2.0, 1.603),
    (INF, 0.2, 1.5276),
    (INF, 0.0, 10001.0),  # 10
    (INF, 0.2, 1.5569),
    (INF, 5.0, 1.5924),
    (-14.002, 1.0, 1.6134),
    (26.714, 5.2, 1.43385),
    (-20.575, 0.2, None),  # 15
    (41.645, 1.2, 1.62374),
    (27.0, 3.5, 1.603),
    (-86.481, 0.2, None),
    (17.238, 3.0, 1.7725),
    (57.3, 17.83, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US9134520B2/example-7")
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
out["fg1"] = value(build(ROWS[15:20], first=16).paraxial.f2())
out["fg2"] = value(build(ROWS[3:15], first=4).paraxial.f2())
out["fg3"] = value(build(ROWS[0:3]).paraxial.f2())
print(json.dumps(out))
