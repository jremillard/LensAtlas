"""Wide-angle lens, 12 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (158.34, 22.06, 1.58913),  # 1
    (409.746, 0.49, None),
    (127.456, 4.412, 1.80518),
    (52.943, 16.667, None),
    (98.876, 4.412, 1.713),  # 5
    (49.861, 17.158, None),
    (441.194, 15.197, 1.74),
    (-105.396, 6.373, 1.7481),
    (52.453, 25.001, 1.62004),
    (-980.431, 0.98, None),  # 10
    (149.516, 17.648, 1.62004),
    (-490.215, 6.373, None),
    (-378.198, 17.648, 1.6172),
    (-79.366, 17.648, None),
    (-110.298, 17.158, 1.78797),  # 15
    (-78.434, 5.392, 1.7847),
    (229.911, 4.902, None),
    (-441.194, 13.236, 1.56384),
    (-80.886, 0.49, None),
    (416.683, 13.726, 1.59319),  # 20
    (-149.978, 188.821497, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4690517A/embodiment-3")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
