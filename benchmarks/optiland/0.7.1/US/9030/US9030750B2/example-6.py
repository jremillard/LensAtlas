"""US9030750B2/example-6: microscope objective, 9 elements, 10 mm, NA 0.46. Optiland 0.7.1.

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
    12: (0.0, 4.55967e-08, 3.98721e-11, -1.7441e-13, 3.52316e-15, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.034, 2.99, 1.723),  # 1
    (-555.043, 2.99, 1.583),
    (5.441, 2.61, None),
    (-5.779, 6.2, 1.639),
    (38.752, 4.5, 1.603),  # 5
    (-11.53, 0.16, None),
    (55.112, 4.46, 1.498),
    (-12.079, 1.46, 1.795),
    (-21.497, 0.2, None),
    (INF, 1.5, 1.517),  # 10
    (INF, 0.2, 1.528),
    (INF, 0.0, 10001.0),
    (INF, 0.2, 1.557),
    (INF, 1.5, 1.517),
    (INF, 0.2, None),  # 15
    (16.598, 3.58, 1.603),
    (-104.559, 0.46, None),
    (14.805, 3.03, 1.652),
    (55.78, 7.57, 1.804),
    (14.879, 4.68, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US9030750B2/example-6")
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
