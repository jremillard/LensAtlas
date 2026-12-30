"""Catadioptric objective for wafer inspection, NA 0.98, 1 mm field. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.266  # um
STOP = 11
EPD = 0.77  # no value depends on it

ROWS = [  # radius, thickness, index
    (-34.690724, 5.0, 1.499776),  # 1
    (-32.508483, 0.1, None),
    (251.168193, 4.0, 1.499776),
    (25.262657, 6.670812, None),
    (512.120638, 5.0, 1.499776),  # 5
    (-85.950636, 0.1, None),
    (24.03021, 13.002285, 1.499776),
    (386.838892, 6.258149, None),
    (-38.824067, 3.25, 1.499776),
    (INF, 0.0, None),  # 10
    (INF, 0.0, None),
    (INF, 13.615825, None),
    (28.596934, 20.0, 1.499776),
    (20.398707, 3.564297, None),
    (53.168289, 8.560685, 1.499776),  # 15
    (-25.471785, 0.1, None),
    (24.150867, 4.0, 1.499776),
    (-265.293182, 10.5, None),
    (INF, 47.439408, None),
    (INF, 14.890298, 1.499776),  # 20
    (INF, -14.890298, "mirror"),
    (INF, -47.439408, None),
    (75.80846, 47.439408, "mirror"),
    (INF, 14.890298, 1.499776),
    (INF, 0.5, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7136159B2/table-3")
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
