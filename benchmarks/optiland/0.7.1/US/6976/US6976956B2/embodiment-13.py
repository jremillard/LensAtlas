"""Stereo endoscope with relay lenses, embodiment 13. Optiland 0.7.1.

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
    (14.7408, 0.5, 1.883),
    (1.5441, 0.4, None),
    (INF, 0.572, 1.8061),  # 5
    (INF, 7.966, 1.8061),
    (-5.9996, 0.3, None),
    (38.8172, 1.36, 1.60311),
    (-54.025, 1.04, None),
    (10.8354, 11.72, 1.60311),  # 10
    (-36.1554, 1.0, 1.84666),
    (5.7085, 1.444, None),
    (17.6383, 1.0, 1.84666),
    (5.3388, 3.339, 1.60311),
    (-10.4808, 0.3, None),  # 15
    (10.4139, 2.316, 1.72916),
    (1299.7086, 12.0, None),
    (20.9531, 28.137, 1.51633),
    (-9.0377, 1.029, 1.85026),
    (-17.1424, 0.3, None),  # 20
    (37.8341, 1.462, 1.8061),
    (INF, 26.759, 1.51633),
    (INF, 1.462, 1.8061),
    (-37.8341, 0.3, None),
    (17.1424, 1.029, 1.85026),  # 25
    (9.0377, 28.137, 1.51633),
    (-20.9531, 14.0, None),
    (20.9531, 28.137, 1.51633),
    (-9.0377, 1.029, 1.85026),
    (-17.1424, 0.3, None),  # 30
    (37.8341, 1.462, 1.8061),
    (INF, 26.759, 1.51633),
    (INF, 1.462, 1.8061),
    (-37.8341, 0.3, None),
    (17.1424, 1.029, 1.85026),  # 35
    (9.0377, 28.137, 1.51633),
    (-20.9531, 14.0, None),
    (20.9531, 28.137, 1.51633),
    (-9.0377, 1.029, 1.85026),
    (-17.1424, 0.3, None),  # 40
    (37.8341, 1.462, 1.8061),
    (INF, 26.759, 1.51633),
    (INF, 1.462, 1.8061),
    (-37.8341, 0.3, None),
    (17.1424, 1.029, 1.85026),  # 45
    (9.0377, 28.137, 1.51633),
    (-20.9531, 19.0, None),
    (-13.4332, 7.0, 1.72916),
    (-11.0047, 0.3, None),
    (17.1878, 5.837, 1.618),  # 50
    (57.8341, 7.0, 1.5927),
    (38.7072, 4.174, None),
    (-8.1955, 6.919, 1.7552),
    (42.2429, 10.0, 1.72916),
    (-19.4465, 0.3, None),  # 55
    (944.8567, 4.699, 1.816),
    (-50.3836, 18.931, None),
    (136.6914, 5.0, 1.51633),
    (-21.5686, 5.0, 1.78472),
    (-47.7722, 3.0, None),  # 60
    (24.4617, 5.0, 1.5725),
    (207.2457, 24.0, None),  # 62
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6976956B2/embodiment-13")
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
