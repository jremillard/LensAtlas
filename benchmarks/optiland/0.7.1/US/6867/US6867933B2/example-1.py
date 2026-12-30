"""Wide-angle lens for a digital camera that crops the picture, 4.72 mm, f/2.8, 110 degrees, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.0127873, -0.00384221, 0.00060876, -2.84514e-05),
    2: (0.0, -0.0430295, -0.0115384, 0.00659233, -0.00127669),
    9: (0.0, -0.0270423, 0.00787697, -0.00165341, 0.000137393),
    10: (0.0, -0.0926774, 0.0196628, -0.00247074, 0.000145771),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.79, 2.011, 1.493),  # 1
    (1.968, 0.729, None),
    (-56.369, 1.226, 1.62406),
    (-4.224, 0.701, None),
    (INF, 0.1, None),  # 5
    (4.523, 1.885, 1.69829),
    (-3.0, 1.0, 1.7985),
    (92.203, 0.229, None),
    (4.149, 1.519, 1.493),
    (8.413, 0.8, None),  # 10
    (INF, 0.3, 1.5168),
    (INF, 0.5, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6867933B2/example-1")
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
