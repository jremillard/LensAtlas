"""Catadioptric objective for wafer inspection, NA 0.97, 1 mm field. Optiland 0.7.1.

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
    (-33.497056, 5.689687, 1.499776),  # 1
    (-32.189281, 0.1, None),
    (196.880765, 4.0, 1.499776),
    (25.684572, 6.56021, None),
    (357.899464, 5.0, 1.499776),  # 5
    (-90.078811, 0.1, None),
    (24.037819, 12.75, 1.499776),
    (432.836029, 5.920196, None),
    (-40.013173, 3.25, 1.499776),
    (INF, 0.0, None),  # 10
    (INF, 0.0, None),
    (INF, 10.62412, None),
    (26.394355, 20.0, 1.499776),
    (19.724315, 4.038458, None),
    (128.412673, 9.508548, 1.499776),  # 15
    (-24.741473, 0.1, None),
    (21.128369, 4.0, 1.499776),
    (-155.179382, 10.5, None),
    (INF, 47.457785, None),
    (INF, 14.508002, 1.499776),  # 20
    (INF, -14.508002, "mirror"),
    (INF, -47.457785, None),
    (75.786086, 47.457785, "mirror"),
    (INF, 14.508002, 1.499776),
    (INF, 0.5, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7136159B2/table-2")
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
