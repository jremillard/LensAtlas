"""Camera lens, 5 elements, 19 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.95  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-0.65434, 0.0003, 0.0, 0.0, 0.0, 0.0),
    6: (-1.10165, 0.00071, -2e-05, 0.0, 0.0, 0.0),
    7: (-99.0, -0.00144, 0.00012, 0.0, 0.0, 0.0),
    8: (0.04811, -0.00332, 1e-05, -1e-05, 0.0, 0.0),
    9: (0.03444, -0.00286, 0.00019, -1e-05, 0.0, 0.0),
    10: (71.93392, -0.00288, 0.00032, -2e-05, 0.0, 0.0),
    11: (-0.24152, -0.00277, -6e-05, 4e-05, -1e-05, 0.0),
    12: (-0.0475, -0.00558, 0.00034, 0.0001, 2e-05, -1e-05),
    13: (-1.13402, -0.00556, 0.0003, 9e-05, 1e-05, 0.0),
    14: (-7.13739, -0.00358, -1e-05, 4e-05, 1e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 6.0, None),  # 1
    (INF, 6.0, 1.723),
    (INF, 4.0, 1.723),
    (INF, 2.35, None),
    (4.96, 2.341, 1.534),  # 5
    (-15.58, 0.1, None),
    (-94.88, 0.888, 1.639),
    (4.14, 1.242, None),
    (3.95, 0.961, 1.671),
    (33.13, 0.1, None),  # 10
    (13.7, 0.5, 1.639),
    (3.01, 1.228, None),
    (6.25, 0.899, 1.544),
    (10.61, 8.353, None),
    (INF, 0.21, 1.519),  # 15
    (INF, 1.174, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11796760B2/table-3")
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
