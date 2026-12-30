"""Catadioptric objective for wafer inspection, NA 0.98, 2 mm field. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.266  # um
STOP = 1
EPD = 0.38  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (INF, 56.10343, None),
    (172.92817, 6.5, 1.499776),
    (-51.1564, 1.0, None),
    (36.69504, 7.0, 1.499776),  # 5
    (-101.81708, 9.33307, None),
    (-40.11542, 3.0, 1.499776),
    (-131.54232, 32.30953, None),
    (-10.542, 5.29845, 1.499776),
    (-13.00226, 126.3807, None),  # 10
    (-1615.27308, 4.5, 1.499776),
    (60.17164, 7.97588, None),
    (-26045.0, 7.5, 1.499776),
    (-107.86582, 0.1, None),
    (407.32327, 8.0, 1.499776),  # 15
    (-158.71706, 0.1, None),
    (41.13105, 22.90344, 1.499776),
    (476.7402, 8.02351, None),
    (-108.54992, 17.81428, 1.499776),
    (52.28708, 32.71346, None),  # 20
    (744.72666, 17.0, 1.499776),
    (-47.71508, 21.2116, None),
    (112.01284, 7.0, 1.499776),
    (-132.26649, 0.1, None),
    (46.50995, 6.0, 1.499776),  # 25
    (213.25215, 13.0, None),
    (INF, 51.58643, None),
    (INF, 26.79611, 1.499776),
    (INF, -26.79611, "mirror"),
    (INF, -51.58643, None),  # 30
    (88.23207, 51.58643, "mirror"),
    (INF, 26.79611, 1.499776),
    (INF, 0.75, None),  # 33
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7136159B2/table-7")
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
out["f"] = focal_length(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
