"""Wide-angle lens, 9 elements, 20.09999 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-1.0, -2.6702e-10, 8.7039e-13, 3.0516e-15, -1.266e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (123.1835, 3.6624, 1.48749),  # 1
    (-453.8146, 3.5, None),
    (75.115, 1.6712, 1.62041),
    (24.435, 5.015, None),
    (-3055.3564, 1.5, 1.72),  # 5
    (29.1066, 22.4457, None),
    (-516.9597, 5.0, 1.76182),
    (-59.9109, 30.3432, None),
    (INF, 2.0, None),
    (37.2341, 1.7, 1.7),  # 10
    (24.7815, 2.5, None),
    (-116.7301, 5.0, 1.78472),
    (-98.1781, 8.4026, None),
    (40.4685, 5.0, 1.48749),
    (-50.8073, 16.1075, None),  # 15
    (50.0784, 1.6, 1.76182),
    (25.7795, 2.9061, None),
    (35.6972, 4.9318, 1.48749),
    (-61.0752, 2.2144, None),
    (1421000.0, 0.0, 1001.0),  # 20
    (INF, 2.0, 1.694),
    (INF, 1.5, None),
    (INF, 10.0, 1.51633),
    (INF, 1.0, None),
    (INF, 50.0, 1.58267),  # 25
    (INF, 1.4999, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5923479A/example-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["fg1"] = focal_length(build(ROWS[0:8], first=1))
out["fg2"] = focal_length(build(ROWS[9:26], first=10))
print(json.dumps(out))
