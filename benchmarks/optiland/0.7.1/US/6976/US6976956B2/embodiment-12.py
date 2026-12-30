"""Stereo endoscope with relay lenses, embodiment 12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.25  # no value depends on it
DISTANCE = 42.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.4, 1.7682),  # 1
    (INF, 0.5, None),
    (-5.6176, 8.0, 1.883),
    (INF, 8.0, 1.883),
    (-10.6525, 1.727, None),  # 5
    (225.1706, 1.024, 1.60311),
    (794.5057, 0.803, None),
    (7.7627, 3.448, 1.6968),
    (7.0551, 1.2, 1.84666),
    (6.6689, 1.754, None),  # 10
    (21.0094, 1.0, 1.84666),
    (5.2971, 3.637, 1.60311),
    (-17.1652, 0.3, None),
    (9.0345, 2.401, 1.72916),
    (40.5646, 12.0, None),  # 15
    (19.9468, 30.262, 1.51633),
    (-9.0769, 1.018, 1.85026),
    (-18.5715, 0.3, None),
    (34.7626, 3.093, 1.8061),
    (INF, 19.606, 1.51633),  # 20
    (INF, 3.093, 1.8061),
    (-34.7626, 0.3, None),
    (18.5715, 1.018, 1.85026),
    (9.0769, 30.262, 1.51633),
    (-19.9468, 14.0, None),  # 25
    (19.9468, 30.262, 1.51633),
    (-9.0769, 1.018, 1.85026),
    (-18.5715, 0.3, None),
    (34.7626, 3.093, 1.8061),
    (INF, 19.606, 1.51633),  # 30
    (INF, 3.093, 1.8061),
    (-34.7626, 0.3, None),
    (18.5715, 1.018, 1.85026),
    (9.0769, 30.262, 1.51633),
    (-19.9468, 14.0, None),  # 35
    (19.9468, 30.262, 1.51633),
    (-9.0769, 1.018, 1.85026),
    (-18.5715, 0.3, None),
    (34.7626, 3.093, 1.8061),
    (INF, 19.606, 1.51633),  # 40
    (INF, 3.093, 1.8061),
    (-34.7626, 0.3, None),
    (18.5715, 1.018, 1.85026),
    (9.0769, 30.262, 1.51633),
    (-19.9468, 19.0, None),  # 45
    (-11.8408, 5.82, 1.72916),
    (-9.1946, 0.3, None),
    (24.0775, 10.0, 1.618),
    (-26.2109, 7.0, 1.5927),
    (63.4749, 3.0, None),  # 50
    (-8.3204, 5.376, 1.7552),
    (-38.8722, 10.0, 1.72916),
    (-19.1304, 3.0, None),
    (-83.1506, 7.0, 1.816),
    (-41.8244, 8.346, None),  # 55
    (-26.1283, 4.325, 1.51633),
    (-7.8805, 4.552, 1.78472),
    (-14.488, 0.3, None),
    (31.7804, 5.0, 1.5725),
    (6326.3883, 36.032, None),  # 60
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6976956B2/embodiment-12")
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
