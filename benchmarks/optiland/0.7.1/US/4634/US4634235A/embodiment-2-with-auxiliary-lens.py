"""Camera lens, 8 elements, 31 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (13.149, 4.92, 1.744),  # 1
    (34.075, 0.94, None),
    (-100.091, 1.72, 1.7618),
    (12.93, 1.87, None),
    (41.372, 1.06, 1.72342),  # 5
    (15.567, 2.55, 1.834),
    (-45.613, 0.5, None),
    (42.187, 1.3, 1.8061),
    (-92.387, 0.5, None),
    (-16.89, 0.9, 1.5934),  # 10
    (74.883, 0.2, None),
    (287.146, 2.2, 1.7725),
    (-18.93, 0.1, None),
    (36.007, 1.0, 1.5934),
    (19.204, 20.71208, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4634235A/embodiment-2-with-auxiliary-lens")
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
