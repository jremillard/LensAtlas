"""Telephoto lens, 11 elements, 242.5 mm, f/2. Optiland 0.7.1.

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
    (172.5356, 18.0, 1.60311),  # 1
    (-737.8629, 0.4901, None),
    (111.332, 16.3, 1.497),
    (562.81, 7.5, None),
    (-1884.602, 7.5, 1.6398),  # 5
    (96.627, 6.9993, None),
    (127.552, 12.2, 1.497),
    (1391.5963, 34.475, None),
    (-243.0338, 8.7, 1.734),
    (-125.9238, 7.0, 1.4645),  # 10
    (184.0246, 8.18, None),
    (1625.5754, 8.5, 1.68893),
    (-172.9688, 6.0, 1.49831),
    (75.1687, 44.0, None),
    (184.4792, 7.5, 1.7725),  # 15
    (-96.3731, 3.0002, None),
    (-89.2549, 3.0, 1.60342),
    (68.7166, 7.5, 1.6779),
    (-563.0149, 80.94783, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4478497A/master-lens")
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
