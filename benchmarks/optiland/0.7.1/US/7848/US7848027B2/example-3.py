"""US7848027B2/example-3: microscope objective, 13 elements, 2 mm, NA 0.8. Optiland 0.7.1.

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
    7: (0.0, 3.87597e-08, 6.36546e-13, -3.74049e-15, -7.79187e-18, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-4.851, 0.96, 1.624),  # 1
    (3.748, 2.47, 1.755),
    (-4.497, 0.98, 1.744),
    (12.648, 10.95, None),
    (INF, 2.0, 1.517),  # 5
    (INF, 0.2, 1.528),
    (INF, 0.0, 10001.0),
    (INF, 0.2, 1.557),
    (INF, 2.0, 1.517),
    (INF, 1.83, None),  # 10
    (-35.41, 0.97, 1.804),
    (16.869, 4.63, 1.498),
    (-17.067, 0.18, None),
    (18.406, 5.5, 1.498),
    (-16.853, 1.48, 1.654),  # 15
    (17.07, 5.47, 1.498),
    (-24.291, 0.2, None),
    (21.356, 6.71, 1.498),
    (-16.671, 1.3, 1.624),
    (78.96, 0.21, None),  # 20
    (19.912, 3.21, 1.498),
    (129.471, 0.16, None),
    (11.278, 2.9, 1.603),
    (20.141, 0.11, None),
    (6.831, 2.78, 1.835),  # 25
    (9.091, 5.62, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US7848027B2/example-3")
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
