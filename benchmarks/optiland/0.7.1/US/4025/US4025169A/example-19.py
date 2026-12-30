"""Camera lens, 11 elements, 1 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (3.38273, 0.139963, 1.63854),  # 1
    (1.61177, 0.370064, None),
    (-52.57847, 0.244159, 1.6727),
    (-4.06399, 0.301373, None),
    (1.98189, 0.406607, 1.744),  # 5
    (0.83213, 0.954689, None),
    (-1.00073, 0.643115, 1.62299),
    (-1.38657, 0.088154, None),
    (4.65051, 0.300803, 1.62299),
    (-3.79456, 0.001678, None),  # 10
    (1.71929, 0.334326, 1.70181),
    (7.69345, 0.341608, None),
    (5.24069, 0.093388, 1.80518),
    (1.26146, 0.211105, None),
    (7.85137, 0.108288, 1.80518),  # 15
    (1.57841, 0.319259, 1.48749),
    (-2.70741, 0.001678, None),
    (1.87531, 0.181039, 1.65844),
    (-300.6715, 0.001678, None),
    (4.84509, 0.326071, 1.62299),  # 20
    (-23.38907, 1.37352, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025169A/example-19")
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
