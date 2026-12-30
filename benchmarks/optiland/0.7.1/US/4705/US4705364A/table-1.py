"""Camera lens, 9 elements, 100 mm, f/2.8. Optiland 0.7.1.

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
    (187.432, 24.992, 1.5168),  # 1
    (105.192, 49.984, None),
    (201.287, 9.997, 1.77279),
    (91.11, 55.483, None),
    (114.449, 24.992, 1.67003),  # 5
    (-737.24, 13.496, None),
    (326.483, 47.485, 1.6935),
    (-92.026, 23.993, 1.7552),
    (-207.78, 4.998, None),
    (INF, 14.995, None),  # 10
    (-60.235, 4.998, 1.7847),
    (-139.846, 25.992, 1.6968),
    (-70.366, 2.499, None),
    (2086.164, 18.994, 1.79668),
    (-128.995, 8.997, None),  # 15
    (-72.981, 9.997, 1.58144),
    (-215.418, 103.904, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4705364A/table-1")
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
out["f_L3"] = focal_length(build(ROWS[4:9]))
print(json.dumps(out))
