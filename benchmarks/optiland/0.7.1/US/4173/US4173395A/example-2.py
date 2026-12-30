"""Wide-angle lens, 9 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (156.38, 5.36, 1.58913),  # 1
    (74.059, 25.37, None),
    (192.96, 10.72, 1.62041),
    (-679.98, 0.18, None),
    (53.272, 4.82, 1.62041),  # 5
    (34.84, 17.87, None),
    (-170.094, 38.41, 1.49782),
    (-308.92, 0.36, None),
    (138.29, 10.72, 1.834),
    (-319.709, 12.51, None),  # 10
    (-768.567, 14.58, 1.74077),
    (98.267, 4.11, None),
    (-209.53, 6.07, 1.8061),
    (-65.027, 2.5, None),
    (-104.49, 5.36, 1.6727),  # 15
    (84.689, 10.72, 1.735),
    (-84.716, 134.59, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4173395A/example-2")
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
