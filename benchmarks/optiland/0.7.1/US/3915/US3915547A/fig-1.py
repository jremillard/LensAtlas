"""Camera lens, 8 elements, 198.018 mm, f/2. Optiland 0.7.1.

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
    (186.7662, 17.399, 1.60729),  # 1
    (-186.7662, 5.1816, 1.61328),
    (INF, 9.6266, None),
    (186.7662, 17.399, 1.60729),
    (-186.7662, 5.1816, 1.61328),  # 5
    (60.0202, 22.1996, 1.60729),
    (INF, 4.9022, None),
    (-186.7662, 5.1816, 1.61328),
    (186.7662, 29.6926, None),
    (211.0232, 18.542, 1.60729),  # 10
    (-186.7662, 108.966, None),
    (-39.624, 1.9812, 1.72),
    (-60.0202, 7.493, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US3915547A/fig-1")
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
out["f_a"] = focal_length(build(ROWS[0:3]))
out["f_b"] = focal_length(build(ROWS[3:7]))
out["f_c"] = focal_length(build(ROWS[7:9]))
out["f_d"] = focal_length(build(ROWS[9:11]))
out["f_e"] = focal_length(build(ROWS[11:13]))
print(json.dumps(out))
