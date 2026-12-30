"""Close-up lens, 7 elements, 36.05 mm, f/2.878. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10
    1: (INF, 1.6),
    2: (37.7, 21.6),
}


def rows(d10):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (48.89355, 1.117, 1.83483),  # 1
        (14.84912, 9.753, None),
        (27.61959, 3.6, 1.90366),
        (-56.02352, 4.909, None),
        (INF, 3.099, None),  # 5
        (-26.79467, 2.0, 1.84666),
        (19.62647, 8.104, 1.48749),
        (-19.67172, 0.3, None),
        (119.69735, 2.8, 1.834),
        (-43.16307, d10, None),  # 10
        (37.98243, 2.0, 1.84666),
        (109.00939, 1.1, 1.62004),
        (20.07396, 39.772, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7808726B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m"] = magnification(lens)
print(json.dumps(out))
