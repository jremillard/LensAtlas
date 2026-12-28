"""US9366850B2/example-6: microscope objective, 9 elements, 10 mm, NA 0.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 6

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    9: (0.0, 5.5e-08, -3.45643e-10, 6.04217e-12, -4.24525e-14, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-9.751, 1.0, 1.564),  # 1
    (6.601, 1.8, 1.847),
    (12.767, 3.3, None),
    (-8.351, 1.0, 1.804),
    (80.027, 2.9, 1.548),  # 5
    (-11.035, 0.8, None),
    (INF, 2.8, 1.517),
    (INF, 0.1, 1.528),
    (INF, 0.0, 10001.0),
    (INF, 0.1, 1.557),  # 10
    (INF, 2.8, 1.517),
    (INF, 0.5, None),
    (289.941, 1.0, 1.801),
    (26.174, 4.9, 1.498),
    (-18.895, 0.2, None),  # 15
    (66.292, 4.9, 1.498),
    (-16.78, 1.0, 1.785),
    (-27.256, 0.2, None),
    (29.86, 3.6, 1.713),
    (-82.361, 30.66, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US9366850B2/example-6")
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
out["fg1"] = value(build(ROWS[6:20], first=7).paraxial.f2())
out["fg2"] = value(build(ROWS[0:6]).paraxial.f2())
print(json.dumps(out))
