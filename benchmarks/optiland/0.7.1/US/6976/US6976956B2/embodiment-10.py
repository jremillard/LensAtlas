"""Stereo endoscope with relay lenses, embodiment 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.25  # no value depends on it
DISTANCE = 42.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.4, 1.7682),  # 1
    (INF, 0.5, None),
    (-15.1509, 0.5, 1.883),
    (1.8541, 0.4, None),
    (INF, 1.471, 1.8061),  # 5
    (INF, 8.0, 1.8061),
    (-6.34, 0.3, None),
    (29.8778, 6.98, 1.60311),
    (-76.5455, 2.0, None),
    (11.8863, 12.0, 1.60311),  # 10
    (-14.2286, 1.0, 1.84666),
    (6.6719, 1.327, None),
    (16.2399, 1.0, 1.84666),
    (6.8781, 2.641, 1.60311),
    (-16.3999, 0.3, None),  # 15
    (9.6243, 2.045, 1.72916),
    (42.1473, 12.0, None),
    (20.3224, 28.648, 1.51633),
    (-9.127, 1.0, 1.85026),
    (-17.5105, 0.3, None),  # 20
    (37.3211, 2.038, 1.8061),
    (INF, 25.393, 1.51633),
    (INF, 2.038, 1.8061),
    (-37.3211, 0.3, None),
    (17.5105, 1.0, 1.85026),  # 25
    (9.127, 28.648, 1.51633),
    (-20.3224, 14.0, None),
    (20.3224, 28.648, 1.51633),
    (-9.127, 1.0, 1.85026),
    (-17.5105, 0.3, None),  # 30
    (37.3211, 2.038, 1.8061),
    (INF, 25.393, 1.51633),
    (INF, 2.038, 1.8061),
    (-37.3211, 0.3, None),
    (17.5105, 1.0, 1.85026),  # 35
    (9.127, 28.648, 1.51633),
    (-20.3224, 14.0, None),
    (20.3224, 28.648, 1.51633),
    (-9.127, 1.0, 1.85026),
    (-17.5105, 0.3, None),  # 40
    (37.3211, 2.038, 1.8061),
    (INF, 25.393, 1.51633),
    (INF, 2.038, 1.8061),
    (-37.3211, 0.3, None),
    (17.5105, 1.0, 1.85026),  # 45
    (9.127, 28.648, 1.51633),
    (-20.3224, 17.0, None),
    (-14.8821, 2.846, 1.72916),
    (-8.8016, 0.3, None),
    (15.1352, 4.084, 1.618),  # 50
    (-7.3338, 1.0, 1.5927),
    (9.5056, 4.0, None),
    (-16.8952, 2.0, 1.7552),
    (-13.2379, 2.0, 1.72916),
    (-23.2387, 0.3, None),  # 55
    (22.9913, 2.0, 1.816),
    (89.7162, 15.0, None),
    (INF, 6.0, None),
    (INF, 4.0, None),
    (22.5828, 1.0, 1.78472),  # 60
    (6.1627, 3.276, 1.55963),
    (9.4965, 1.747, None),
    (13.6433, 3.041, 1.60311),
    (-11.698, 29.78, None),  # 64
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6976956B2/embodiment-10")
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
