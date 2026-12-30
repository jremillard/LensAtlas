"""Lithography lens with mirrors, 248 nm, NA 0.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 17.9079  # of the object

ROWS = [  # radius, thickness, index
    (154.729, 17.442, 1.50839),  # 1
    (147.836, 17.86, None),
    (642.694, 17.442, 1.50839),
    (-939.006, 240.837, None),
    (-236.132, 20.93, 1.50839),  # 5
    (-343.127, 85.549, None),
    (694.2, 25.116, 1.50839),
    (-370.976, 175.727, None),
    (INF, 120.558, 1.50839),
    (INF, 2.016, None),  # 10
    (540.41, 13.953, 1.50839),
    (-299.296, 4.842, None),
    (-184.842, 7.757, 1.50839),
    (2217.512, 8.155, None),
    (-305.041, -8.155, "mirror"),  # 15
    (2217.512, -7.757, 1.50839),
    (-184.842, -4.842, None),
    (-299.296, -13.953, 1.50839),
    (540.41, -2.016, None),
    (INF, -55.814, 1.50839),  # 20
    (INF, 61.395, "mirror"),
    (INF, 1.101, None),
    (90.557, 11.163, 1.50839),
    (184.45, 2.016, None),
    (75.556, 11.163, 1.50839),  # 25
    (64.512, 5.262, None),
    (113.909, 32.289, 1.50839),
    (813.059, 1.116, None),
    (211.059, 6.455, 1.50839),
    (INF, 5.581, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4953960A/embodiment-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
