"""Lithography lens with a concave mirror, 193 nm, NA 0.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 24  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 23.0  # of the object

ROWS = [  # radius, thickness, index
    (783.166, 16.0, 1.560294),  # 1
    (-515.921, 37.0, None),
    (352.768, 18.6, 1.560294),
    (-777.475, 58.5, None),
    (121.651, 18.0, 1.560294),  # 5
    (251.178, 8.8, None),
    (409.772, 8.2, 1.560294),
    (163.421, 9.0, None),
    (211.582, 8.038, 1.560294),
    (111.743, 204.7, None),  # 10
    (784.023, 9.5, 1.560294),
    (459.714, 22.8, None),
    (-187.597, 9.0, 1.560294),
    (-289.859, 0.5, None),
    (412.963, 15.1, 1.560294),  # 15
    (734.6, 9.3, None),
    (INF, 15.5, 1.560294),
    (-440.338, 5.0, None),
    (INF, 75.0, 1.560294),
    (INF, -75.0, "mirror"),  # 20
    (INF, -2.0, None),
    (INF, -6.0, 1.560294),
    (INF, -10.013, None),
    (306.965, 10.013, "mirror"),
    (INF, 6.0, 1.560294),  # 25
    (INF, 2.0, None),
    (INF, 150.0, 1.560294),
    (INF, 2.0, None),
    (INF, 6.0, 1.560294),
    (INF, 2.0, None),  # 30
    (105.5, 11.95, 1.560294),
    (417.322, 5.2, None),
    (-295.611, 7.2, 1.560294),
    (INF, 2.242, None),
    (353.817, 17.033, 1.560294),  # 35
    (-791.855, 1.2, None),
    (417.369, 18.0, 1.560294),
    (-787.124, 2.1, None),
    (252.726, 12.4, 1.5010724),
    (702.015, 6.205, None),  # 40
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6101047A/table-1")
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
