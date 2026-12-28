"""US9366850B2/example-3: microscope objective, 11 elements, 4 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.2

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    6: (0.0, 6.25e-08, -3.43765e-11, 5.81951e-19, 3.38276e-20, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-5.227, 0.8, 1.603),  # 1
    (3.896, 1.7, 1.80518),
    (12.85, 8.0, None),
    (INF, 2.0, 1.5168),
    (INF, 0.2, 1.5276),  # 5
    (INF, 0.0, 10001.0),
    (INF, 0.2, 1.5569),
    (INF, 2.0, 1.5168),
    (INF, 1.0, None),
    (-18.157, 1.0, 1.7725),  # 10
    (15.658, 5.5, 1.49782),
    (-6.48, 1.2, 1.76684),
    (-10.728, 0.2, None),
    (256.938, 4.5, 1.603),
    (-13.432, 1.0, 1.744),  # 15
    (30.745, 5.0, 1.49782),
    (-22.36, 0.2, None),
    (35.44, 1.2, 1.7495),
    (22.0, 5.0, 1.49782),
    (-22.922, 0.2, None),  # 20
    (17.326, 2.9, 1.72916),
    (65.565, 20.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US9366850B2/example-3")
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
out["fg1"] = value(build(ROWS[3:22], first=4).paraxial.f2())
out["fg2"] = value(build(ROWS[0:3]).paraxial.f2())
print(json.dumps(out))
