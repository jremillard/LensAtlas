"""US9134520B2/example-10: microscope objective, 10 elements, 10.03 mm, NA 0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 15.045

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    7: (0.0, 1.6667e-08, -3.83938e-14, 1.86752e-16, 6.20047e-19, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-13.348, 1.15, 1.51742),  # 1
    (41.588, 4.6, 1.71736),
    (-24.623, 14.8, None),
    (-166.877, 1.2, 1.7552),
    (26.099, 3.8, 1.603),  # 5
    (INF, 0.2, 1.5276),
    (INF, 0.0, 10001.0),
    (INF, 0.2, 1.5569),
    (INF, 4.0, 1.5168),
    (-57.175, 0.15, None),  # 10
    (24.188, 7.65, 1.49782),
    (-17.138, 1.5, 1.6134),
    (21.131, 5.3, 1.49782),
    (-93.917, 0.15, None),
    (15.368, 5.4, 1.49782),  # 15
    (494.981, 0.15, None),
    (8.542, 10.0, 1.72916),
    (5.203, 1.426, None),
    (INF, 0.17, 1.52216),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US9134520B2/example-10")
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
out["fg1"] = value(build(ROWS[10:18], first=11).paraxial.f2())
out["fg2"] = value(build(ROWS[3:10], first=4).paraxial.f2())
out["fg3"] = value(build(ROWS[0:3]).paraxial.f2())
print(json.dumps(out))
