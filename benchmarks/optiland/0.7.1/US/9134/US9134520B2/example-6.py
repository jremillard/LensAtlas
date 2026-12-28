"""US9134520B2/example-6: microscope objective, 10 elements, 10.076 mm, NA 0.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 7.0532

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    9: (0.0, 2.77779e-08, -5.65073e-14, 2.12592e-16, 1.96429e-19, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-11.185, 1.0, 1.72916),  # 1
    (9.4, 2.0, 1.84666),
    (35.297, 12.0, None),
    (-46.452, 1.4, 1.72342),
    (58.825, 3.8, 1.49782),  # 5
    (-20.449, 0.2, None),
    (-316.639, 2.0, 1.5168),
    (INF, 0.2, 1.5276),
    (INF, 0.0, 10001.0),
    (INF, 0.2, 1.5569),  # 10
    (INF, 4.1, 1.49782),
    (-16.131, 1.3, 1.75692),
    (-26.111, 0.2, None),
    (44.046, 1.2, 1.71736),
    (25.699, 4.7, 1.49782),  # 15
    (-46.962, 0.2, None),
    (22.783, 3.0, 1.755),
    (100.0, 25.95, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US9134520B2/example-6")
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
out["fg1"] = value(build(ROWS[13:18], first=14).paraxial.f2())
out["fg2"] = value(build(ROWS[3:13], first=4).paraxial.f2())
out["fg3"] = value(build(ROWS[0:3]).paraxial.f2())
print(json.dumps(out))
