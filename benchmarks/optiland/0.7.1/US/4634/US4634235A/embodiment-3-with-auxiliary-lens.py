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
    (13.233, 4.84, 1.744),  # 1
    (35.154, 1.1, None),
    (-92.231, 1.42, 1.7618),
    (12.86, 1.87, None),
    (32.293, 3.07, 1.834),  # 5
    (-14.405, 1.49, 1.72342),
    (-70.229, 0.5, None),
    (42.287, 1.3, 1.8061),
    (-76.972, 0.5, None),
    (-17.164, 0.9, 1.5934),  # 10
    (62.261, 0.3, None),
    (3999.342, 2.0, 1.7725),
    (-18.493, 0.1, None),
    (40.652, 1.0, 1.5934),
    (21.31, 20.504408, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4634235A/embodiment-3-with-auxiliary-lens")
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
