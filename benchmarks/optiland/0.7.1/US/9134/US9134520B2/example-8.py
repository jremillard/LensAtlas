"""US9134520B2/example-8: microscope objective, 16 elements, 2.003 mm, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.8042

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    16: (0.0, 2.5e-08, -6.08882e-14, 2.46978e-16, 1.96414e-19, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-5.858, 0.7, 1.6134),  # 1
    (3.931, 2.0, 1.80518),
    (-5.609, 0.8, 1.713),
    (7.015, 10.5, None),
    (-11.538, 1.0, 1.6134),  # 5
    (13.696, 5.3, 1.49782),
    (-5.909, 1.65, 1.72047),
    (-12.594, 0.2, None),
    (-110.8, 1.0, 1.6727),
    (29.639, 4.7, 1.49782),  # 10
    (-20.683, 0.2, None),
    (-2747.644, 5.0, 1.49782),
    (-17.614, 1.2, 1.6134),
    (27.0, 3.2, 1.49782),
    (INF, 0.2, 1.5276),  # 15
    (INF, 0.0, 10001.0),
    (INF, 0.2, 1.5569),
    (INF, 3.0, 1.603),
    (-28.628, 0.1, None),
    (28.903, 1.4, 1.6134),  # 20
    (19.0, 5.8, 1.49782),
    (-37.0, 0.1, None),
    (15.323, 3.65, 1.49782),
    (35.273, 0.1, None),
    (8.907, 3.05, 1.788),  # 25
    (12.14, 8.824, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US9134520B2/example-8")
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
out["fg1"] = value(build(ROWS[19:26], first=20).paraxial.f2())
out["fg2"] = value(build(ROWS[4:19], first=5).paraxial.f2())
out["fg3"] = value(build(ROWS[0:4]).paraxial.f2())
print(json.dumps(out))
