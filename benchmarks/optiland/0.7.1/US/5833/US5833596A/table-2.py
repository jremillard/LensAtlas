"""Infrared endoscope with an infrared camera lens, 4.5 µm, 80 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 42
EPD = 0.44  # no value depends on it
DISTANCE = 38.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 1.0, 1.6239),  # 1
    (INF, 0.2823707, None),
    (-33.63722, 7.82269, 4.0159),
    (-28.4607, 3.321847, None),
    (INF, 2.934969, 2.5102),  # 5
    (21.22424, 0.8502458, None),
    (-23.87346, 2.440304, 4.0159),
    (-10.51052, 3.243984, None),
    (44.92244, 35.42545, 4.0159),
    (-44.92244, 2.933372, None),  # 10
    (-67.0306, 39.93511, 4.0159),
    (-50.79746, 2.44055, None),
    (23.87346, 10.38484, 4.0159),
    (16.17904, 1.191465, None),
    (-16.17904, 10.38484, 4.0159),  # 15
    (-23.87346, 2.44055, None),
    (50.79746, 39.93511, 4.0159),
    (67.0306, 2.933372, None),
    (44.92244, 35.42545, 4.0159),
    (-44.92244, 2.933372, None),  # 20
    (-67.0306, 39.93511, 4.0159),
    (-50.79746, 2.44055, None),
    (23.87346, 10.38484, 4.0159),
    (16.17904, 1.191465, None),
    (-16.17904, 10.38484, 4.0159),  # 25
    (-23.87346, 2.44055, None),
    (50.79746, 39.93511, 4.0159),
    (67.0306, 2.933372, None),
    (44.92244, 4.360447, 4.0159),
    (139.0929, 3.733955, None),  # 30
    (INF, 2.908821, None),
    (-139.0929, 4.360447, 4.0159),
    (-44.92244, 0.6654, None),
    (11.20902, 4.126468, 4.0159),
    (7.2009, 1.462381, None),  # 35
    (INF, 26.75623, 2.5102),
    (38.99154, 0.4084151, None),
    (76.21524, 3.0, 4.0159),
    (-36.02228, 5.451467, None),
    (INF, 1.0, 1.6239),  # 40
    (INF, 4.0, None),
    (INF, 1.016, 3.4223),
    (INF, 1.7272, None),
    (INF, 0.508, 1.6239),
    (INF, 26.162, None),  # 45
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5833596A/table-2")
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
out["bf"] = focus(lens)
print(json.dumps(out))
