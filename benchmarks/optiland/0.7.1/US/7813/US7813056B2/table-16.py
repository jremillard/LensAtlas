"""Wide-angle lens, 3 elements, 2.35 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18
    3: (-3.58, 0.00701, -0.00726, -0.00872, 0.00359, 0.000477, -0.000333, 4.67e-07, 8.2e-06, -1.67e-07, 4.05e-07, 1.87e-07, 8.51e-08, 3.89e-08, -9.86e-09, -8.08e-09, -4.38e-10),
    4: (-0.726, 0.0142, 0.00894, -0.00418, 0.00293, -0.000912, 0.000278, -1.14e-05, -8.4e-06, -2.67e-06, 2.78e-07, 1.07e-06, 9.45e-07, 5.94e-07, 2.53e-07, 1.21e-08, -1.13e-07),
    6: (-29.3, 0.0195, -0.00616, 0.00191, 0.0013, 0.0019, 6.6e-05, -0.000398, -0.000558, -2.34e-05, -1.8e-05, -1.32e-05, -8.4e-06, -3.79e-06, 2.13e-07, 2.66e-06, 3.36e-06),
    7: (-3.49, -0.0101, 0.00495, -0.0101, 0.00341, -0.000256, 9.33e-06, -7.46e-06, 7.52e-07, -1.31e-06, -6.06e-07, -2.51e-07, -8.62e-08, -1.8e-08, 6.65e-09, 1.25e-08, 1.17e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.68, 0.9, 1.5168),  # 1
    (2.39, 1.66, None),
    (-4.6, 4.1, 1.58362),
    (-2.95, 0.58, None),
    (INF, 0.03, None),  # 5
    (-52.9, 2.25, 1.50869),
    (-2.88, 4.784095, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7813056B2/table-16")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
out["bf"] = focus(lens)
print(json.dumps(out))
