"""Angle finder, 9 elements, 370120 mm. Optiland 0.7.1.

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
    (-149.934, 1.6, 1.6968),  # 1
    (-22.05, 0.5, None),
    (48.0, 1.6, 1.6968),
    (-48.0, 4.91, None),
    (-12.358, 1.0, 1.7859),  # 5
    (43.987, 2.34, None),
    (-67.479, 1.0, 1.69895),
    (18.0, 3.0, 1.6968),
    (-24.083, 20.47, None),
    (34.702, 3.0, 1.6968),  # 10
    (649.169, 38.336, None),
    (INF, 4.0, 1.6968),
    (-28.314, 0.2, None),
    (37.567, 7.0, 1.6968),
    (-17.535, 1.5, 1.7552),  # 15
    (-151.679, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4427268A/example-3-x2")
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
out["fat"] = focal_length(build(ROWS[4:6]))
out["fg1"] = focal_length(build(ROWS[0:4]))
out["fg3"] = focal_length(build(ROWS[6:11]))
out["fg4"] = focal_length(build(ROWS[11:16]))
out["ang"] = None  # this program cannot calculate it
print(json.dumps(out))
