"""US9134520B2/example-11: microscope objective, 9 elements, 9.962 mm, NA 0.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8.9658

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    9: (0.0, 2.5e-08, -1.32542e-13, 2.23241e-16, 1.44998e-18, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-12.143, 2.8, 1.51742),  # 1
    (14.581, 3.7, 1.74077),
    (550.436, 15.83, None),
    (1177.04, 1.0, 1.66755),
    (18.485, 5.1, 1.49782),  # 5
    (-30.634, 0.2, None),
    (INF, 1.5, 1.5168),
    (INF, 0.2, 1.5276),
    (INF, 0.0, 10001.0),
    (INF, 0.2, 1.5569),  # 10
    (INF, 1.5, 1.5168),
    (INF, 0.2, None),
    (93.183, 4.5, 1.49782),
    (-18.663, 1.0, 1.64769),
    (-51.899, 0.3, None),  # 15
    (24.083, 3.65, 1.49782),
    (-1362.063, 0.2, None),
    (12.975, 5.46, 1.6516),
    (89.546, 8.8, 1.5927),
    (13.2, 5.561, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US9134520B2/example-11")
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
out["fg1"] = value(build(ROWS[12:20], first=13).paraxial.f2())
out["fg2"] = value(build(ROWS[3:12], first=4).paraxial.f2())
out["fg3"] = value(build(ROWS[0:3]).paraxial.f2())
print(json.dumps(out))
