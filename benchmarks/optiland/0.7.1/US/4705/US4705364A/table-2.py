"""Camera lens, 7 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (263.78, 25.0, 1.5168),  # 1
    (112.495, 50.0, None),
    (113.225, 8.5, 1.84042),
    (75.65, 70.0, None),
    (77.59, 60.0, 1.7481),  # 5
    (-112.495, 10.0, 1.78472),
    (-574.595, 5.0, None),
    (INF, 15.0, None),
    (-39.72, 10.0, 1.72825),
    (-45.05, 2.5, None),  # 10
    (-1528.5, 11.5, 1.62041),
    (-92.29, 10.0, None),
    (-47.83, 7.5, 1.80518),
    (-73.456, 100.847, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4705364A/table-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
out["f_front"] = focal_length(build(ROWS[0:4]))
out["f_L2"] = focal_length(build(ROWS[2:4]))
print(json.dumps(out))
