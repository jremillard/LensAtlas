"""Lithography lens, two times smaller, 100 mm. Optiland 0.7.1.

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
    (44.04882, 6.629734, 1.6935),  # 1
    (346.75669, 0.1, None),
    (35.06825, 5.776424, 1.7003),
    (74.14126, 3.245853, None),
    (149.61818, 3.244472, 1.68893),  # 5
    (23.37074, 3.822617, None),
    (INF, 2.0, 1.60729),
    (34.40785, 3.0, 1.61025),
    (INF, 18.486614, None),
    (-23.7342, 3.291906, 1.6935),  # 10
    (-22.17396, 1.938192, None),
    (-22.29975, 7.911825, 1.68893),
    (-33.86792, 0.1, None),
    (991.26953, 4.62492, 1.61272),
    (-61.12865, 99.7688, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5103342A/embodiment-2")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
