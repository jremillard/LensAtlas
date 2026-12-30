"""Stereo endoscope with relay lenses, embodiment 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.28  # no value depends on it
DISTANCE = 42.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.4, 1.7682),  # 1
    (INF, 0.3, None),
    (2.5311, 1.0, 1.883),
    (0.6002, 0.483, None),
    (INF, 0.492, 1.883),  # 5
    (INF, 2.925, 1.883),
    (-2.9244, 0.3, None),
    (-20.111, 0.5, 1.62004),
    (10.9637, 0.607, 1.788),
    (-6.2777, 0.3, None),  # 10
    (6.1192, 1.86, 1.618),
    (-1.8981, 0.81, 1.84666),
    (-2.7109, 0.302, None),
    (-2.2811, 0.4, 1.78472),
    (-13.8892, 1.289, 1.6968),  # 15
    (-5.43, 7.5, None),
    (18.4228, 37.662, 1.51633),
    (-8.3677, 6.665, 1.85026),
    (-24.4094, 0.3, None),
    (35.7941, 1.0, 1.8061),  # 20
    (INF, 10.0, 1.51633),
    (INF, 1.0, 1.8061),
    (-35.7941, 0.3, None),
    (24.4094, 6.665, 1.85026),
    (8.3677, 37.662, 1.51633),  # 25
    (-18.4228, 10.0, None),
    (18.4228, 37.662, 1.51633),
    (-8.3677, 6.665, 1.85026),
    (-24.4094, 0.3, None),
    (35.7941, 1.0, 1.8061),  # 30
    (INF, 10.0, 1.51633),
    (INF, 1.0, 1.8061),
    (-35.7941, 0.3, None),
    (24.4094, 6.665, 1.85026),
    (8.3677, 37.662, 1.51633),  # 35
    (-18.4228, 10.0, None),
    (18.4228, 37.662, 1.51633),
    (-8.3677, 6.665, 1.85026),
    (-24.4094, 0.3, None),
    (35.7941, 1.0, 1.8061),  # 40
    (INF, 10.0, 1.51633),
    (INF, 1.0, 1.8061),
    (-35.7941, 0.3, None),
    (24.4094, 6.665, 1.85026),
    (8.3677, 37.662, 1.51633),  # 45
    (-18.4228, 5.0, None),
    (INF, 11.0, None),
    (-10.3813, 5.655, 1.816),
    (-8.889, 0.483, None),
    (7.4696, 3.769, 1.72916),  # 50
    (181.6429, 2.093, 1.7552),
    (4.446, 3.047, None),
    (-30.7603, 1.001, 1.5927),
    (41.5845, 1.706, 1.618),
    (-17.8259, 0.342, None),  # 55
    (7.79775, 5.749, 1.72916),
    (12.6259, 39.986, None),  # 57
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6976956B2/embodiment-6")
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
