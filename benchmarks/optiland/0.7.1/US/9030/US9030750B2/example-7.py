"""US9030750B2/example-7: microscope objective, 10 elements, 10 mm, NA 0.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 9.2

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    12: (0.0, 4.61565e-08, 2.28998e-12, -8.36695e-13, 1.0407e-15, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.756, 2.54, 1.749),  # 1
    (-38.618, 3.69, 1.581),
    (6.259, 2.7, None),
    (-6.007, 7.0, 1.702),
    (91.996, 4.01, 1.603),  # 5
    (-10.555, 0.2, None),
    (30.007, 4.5, 1.498),
    (-10.51, 1.41, 1.804),
    (-46.511, 0.21, None),
    (25.335, 3.5, 1.617),  # 10
    (INF, 0.2, 1.528),
    (INF, 0.0, 10001.0),
    (INF, 0.2, 1.557),
    (INF, 3.0, 1.617),
    (-25.437, 0.4, None),  # 15
    (11.344, 2.99, 1.62),
    (-1902.674, 7.49, 1.786),
    (15.373, 4.68, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US9030750B2/example-7")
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
