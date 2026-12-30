"""Catadioptric objective for wafer inspection, NA 0.99, 1 mm field. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.266  # um
STOP = 11
EPD = 0.76  # no value depends on it

ROWS = [  # radius, thickness, index
    (-35.203096, 5.0, 1.499776),  # 1
    (-32.502313, 0.1, None),
    (222.523869, 4.0, 1.499776),
    (24.420515, 6.583213, None),
    (262.694007, 5.0, 1.499776),  # 5
    (-125.01249, 0.1, None),
    (24.105961, 13.752435, 1.499776),
    (778.092175, 6.309114, None),
    (-38.092856, 3.25, 1.499776),
    (INF, 0.0, None),  # 10
    (INF, 0.0, None),
    (INF, 15.423856, None),
    (34.922533, 20.0, 1.499776),
    (22.96053, 3.322518, None),
    (50.507026, 7.0, 1.499776),  # 15
    (-24.636821, 0.1, None),
    (24.316233, 4.0, 1.499776),
    (2052.1, 10.5, None),
    (INF, 47.54169, None),
    (INF, 15.730439, 1.499776),  # 20
    (INF, -15.730439, "mirror"),
    (INF, -47.54169, None),
    (76.143722, 47.54169, "mirror"),
    (INF, 15.730439, 1.499776),
    (INF, 0.5, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7136159B2/table-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
