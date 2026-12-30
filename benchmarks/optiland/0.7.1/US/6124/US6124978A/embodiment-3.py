"""Projection lens for liquid crystal panels, 35.1 mm, F/1.7, version 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 784.5  # of the object

ROWS = [  # radius, thickness, index
    (19.8309, 5.65, 1.608907),  # 1
    (66.9112, 0.3, None),
    (21.8427, 3.5, 1.58481),
    (13.1139, 6.27, None),
    (INF, 8.98, None),  # 5
    (-12.761, 5.0, 1.855042),
    (182.8704, 9.0, 1.808311),
    (-23.1413, 0.3, None),
    (1064.6856, 9.6, 1.839615),
    (-45.2881, 0.3, None),  # 10
    (46.4007, 6.0, 1.839615),
    (270.1556, 7.0, None),
    (INF, 32.0, 1.624084),
    (INF, 0.0, None),
    (INF, 0.7, 1.460075),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124978A/embodiment-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["ratio_1"] = None  # this program cannot calculate it
print(json.dumps(out))
