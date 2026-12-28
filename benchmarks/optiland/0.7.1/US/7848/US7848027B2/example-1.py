"""US7848027B2/example-1: microscope objective, 11 elements, 4 mm, NA 0.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.4

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    6: (0.0, 3.84615e-08, 6.10986e-12, -4.20109e-14, 4.07645e-16, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-6.382, 0.99, 1.64),  # 1
    (5.937, 1.49, 1.847),
    (24.965, 13.0, None),
    (INF, 2.0, 1.517),
    (INF, 0.2, 1.528),  # 5
    (INF, 0.0, 10001.0),
    (INF, 0.2, 1.557),
    (INF, 2.0, 1.517),
    (INF, 2.96, None),
    (-71.692, 0.96, 1.723),  # 10
    (20.925, 3.94, 1.498),
    (-23.853, 0.08, None),
    (45.604, 4.49, 1.498),
    (-13.795, 1.28, 1.613),
    (18.87, 4.53, 1.498),  # 15
    (-41.299, 0.16, None),
    (25.541, 4.0, 1.498),
    (-109.123, 0.11, None),
    (24.548, 1.11, 1.795),
    (16.02, 4.19, 1.498),  # 20
    (-126.51, 0.09, None),
    (11.572, 2.78, 1.903),
    (18.98, 12.1, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US7848027B2/example-1")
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
