"""US9030750B2/table-3: microscope objective, 15 elements, 3.33 mm, NA 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 9.324

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    13: (0.0, 1.92301e-08, -1.018e-10, 3.71803e-13, 4.33291e-15, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.677, 3.3, 1.717),  # 1
    (38.524, 3.9, 1.67),
    (4.601, 2.83, None),
    (-4.373, 7.2, 1.816),
    (53.913, 5.5, 1.62),  # 5
    (-9.179, 0.2, None),
    (-44.159, 1.0, 1.816),
    (24.737, 4.51, 1.498),
    (-20.928, 0.2, None),
    (17.313, 7.71, 1.498),  # 10
    (-14.028, 1.0, 1.816),
    (INF, 0.2, 1.528),
    (INF, 0.0, 10001.0),
    (INF, 0.2, 1.557),
    (INF, 1.0, 1.517),  # 15
    (INF, 0.1, None),
    (17.877, 7.8, 1.498),
    (-17.427, 1.0, 1.72),
    (-269.06, 0.1, None),
    (13.988, 8.0, 1.498),  # 20
    (-17.41, 1.01, 1.517),
    (90.644, 0.12, None),
    (6.752, 3.71, 1.652),
    (10.382, 0.12, None),
    (3.538, 3.37, 2.003),  # 25
    (1.261, 0.65, 1.518),
    (INF, 0.14, 1.515),
    (INF, 0.17, 1.522),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US9030750B2/table-3")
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
