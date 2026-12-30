"""Collimating lens and beam expander for a surveying laser. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.635  # um
STOP = 9  # not given in the patent
EPD = 0.54  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.51455),  # 1
    (INF, 2.65, None),
    (-4.35, 1.8, 1.72623),
    (-3.476, 0.1, None),
    (-59.281, 1.8, 1.69065),  # 5
    (-6.913, 4.38, None),
    (178.091, 1.6, 1.79856),
    (9.253, 2.25, 1.49566),
    (-11.404, 20.0, None),
    (-226.334, 2.5, 1.83925),  # 10
    (41.595, 30.86, None),
    (302.15, 3.8, 1.49566),
    (-42.213, 100.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5978148A/table-11")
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


out = {}
out["f_front"] = focal_length(build(ROWS[9:11]))
out["f_rear"] = focal_length(build(ROWS[11:13]))
out["f_collimator"] = focal_length(build(ROWS[0:9]))
print(json.dumps(out))
