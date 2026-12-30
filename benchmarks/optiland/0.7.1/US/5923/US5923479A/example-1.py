"""Wide-angle lens, 8 elements, 20.05163 mm, f/4.29. Optiland 0.7.1.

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
    18: (-1.0, -1.4932e-10, -4.773e-13, 1.0914e-14, -4.0491e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (104.2263, 5.0, 1.48749),  # 1
    (-1132.0115, 3.0008, None),
    (81.8445, 3.0, 1.58913),
    (24.762, 8.7255, None),
    (1276.065, 3.0, 1.58913),  # 5
    (24.2932, 22.5948, None),
    (-645.0758, 10.0, 1.76182),
    (-58.0117, 11.6142, None),
    (INF, 2.0098, None),
    (29.6045, 1.0, 1.58913),  # 10
    (21.362, 17.0338, None),
    (45.219, 13.3902, 1.48749),
    (-42.1492, 6.5373, None),
    (50.848, 2.0349, 1.76182),
    (25.0239, 2.4911, None),  # 15
    (34.2647, 5.8056, 1.48749),
    (-61.0751, 1.5603, None),
    (1536000.0, 0.0, 1001.0),
    (INF, 2.0, 1.694),
    (INF, 1.5075, None),  # 20
    (INF, 10.0, 1.51633),
    (INF, 1.0, None),
    (INF, 50.0, 1.58267),
    (INF, 1.5018, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5923479A/example-1")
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
out["fg2"] = focal_length(build(ROWS[9:24], first=10))
print(json.dumps(out))
