"""Stereo endoscope that splits the light behind the relay lenses, first embodiment. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.34  # no value depends on it
DISTANCE = 40.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.4, 1.7682),  # 1
    (INF, 0.2, None),
    (INF, 0.8, 1.78472),
    (5.0, 1.4, None),
    (INF, 21.57, 1.883),  # 5
    (INF, 5.6, 1.883),
    (-8.314, 1.1, None),
    (-6.259, 1.0, 1.57501),
    (9.438, 3.5, 1.883),
    (-28.64, 0.7, None),  # 10
    (INF, 11.5, 1.883),
    (-14.132, 1.3, None),
    (-12.955, 1.7, 1.80518),
    (5.883, 5.3, 1.48749),
    (-13.34, 0.3, None),  # 15
    (27.136, 10.2, 1.883),
    (-13.798, 1.2, 1.80518),
    (-90.667, 5.0, None),
    (INF, 5.0, None),
    (18.75, 34.02, 1.62004),  # 20
    (-7.783, 1.98, 1.80518),
    (-24.364, 0.5, None),
    (26.158, 20.0, 1.62004),
    (-26.158, 0.5, None),
    (24.364, 1.98, 1.80518),  # 25
    (7.783, 34.02, 1.62004),
    (-18.75, 10.0, None),
    (18.75, 34.02, 1.62004),
    (-7.783, 1.98, 1.80518),
    (-24.364, 0.5, None),  # 30
    (26.158, 20.0, 1.62004),
    (-26.258, 0.5, None),
    (24.364, 1.98, 1.80518),
    (7.783, 34.02, 1.62004),
    (-18.75, 10.0, None),  # 35
    (18.75, 34.02, 1.62004),
    (-7.783, 1.98, 1.80518),
    (-24.364, 0.5, None),
    (26.158, 20.0, 1.62004),
    (-26.158, 0.5, None),  # 40
    (19.375, 3.0, 1.883),
    (INF, 1.5, 1.72825),
    (8.682, 6.12, None),
    (12.42, 3.0, 1.7725),
    (19.072, 20.78, None),  # 45
    (16.619, 4.0, 1.883),
    (135.138, 6.0, None),  # 47
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5861987A/table-3-1")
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
