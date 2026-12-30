"""Stereo endoscope with relay lenses, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.093  # no value depends on it
DISTANCE = 42.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.4, 1.7682),  # 1
    (INF, 0.3, None),
    (3.8772, 1.527, 1.883),
    (0.7999, 0.449, None),
    (INF, 0.4, 1.8061),  # 5
    (INF, 2.774, 1.8061),
    (-2.6393, 0.3, None),
    (-4.444, 0.4, 1.62004),
    (13.0243, 0.643, 1.788),
    (-3.4953, 0.3, None),  # 10
    (6.6459, 1.858, 1.60311),
    (-1.6646, 0.416, 1.84666),
    (-2.4857, 0.3, None),
    (-2.4171, 0.4, 1.78472),
    (-5.1842, 0.4, 1.6968),  # 15
    (-5.8028, 7.5, None),
    (17.0269, 39.876, 1.51633),
    (-9.1442, 6.48, 1.85026),
    (-25.2664, 0.3, None),
    (38.6357, 1.0, 1.8061),  # 20
    (INF, 10.0, 1.51633),
    (INF, 1.0, 1.8061),
    (-38.6357, 0.3, None),
    (25.2664, 6.48, 1.85026),
    (9.1442, 39.876, 1.51633),  # 25
    (-17.0269, 10.0, None),
    (17.0269, 39.876, 1.51633),
    (-9.1442, 6.48, 1.85026),
    (-25.2664, 0.3, None),
    (38.6357, 1.0, 1.8061),  # 30
    (INF, 10.0, 1.51633),
    (INF, 1.0, 1.8061),
    (-38.6357, 0.3, None),
    (25.2664, 6.48, 1.85026),
    (9.1442, 39.876, 1.51633),  # 35
    (-17.0269, 10.0, None),
    (17.0269, 39.876, 1.51633),
    (-9.1442, 6.48, 1.85026),
    (-25.2664, 0.3, None),
    (38.6357, 1.0, 1.8061),  # 40
    (INF, 10.0, 1.51633),
    (INF, 1.0, 1.8061),
    (-38.6357, 0.3, None),
    (25.2664, 6.48, 1.85026),
    (9.1442, 39.876, 1.51633),  # 45
    (-17.0269, 5.001, None),  # 46
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6976956B2/embodiment-3")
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
print(json.dumps(out))
