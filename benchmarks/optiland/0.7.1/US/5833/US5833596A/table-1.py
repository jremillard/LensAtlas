"""Infrared endoscope that shows heat, 3 to 5 µm, 68 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 0.48  # no value depends on it
DISTANCE = 50.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.25, 1.6239),  # 1
    (INF, 0.2, None),
    (57.58571, 0.3987758, 4.0159),
    (9.425214, 0.5789028, None),
    (88.87686, 7.627548, 4.0159),  # 5
    (-15.36183, 3.957111, None),
    (38.17246, 1.559314, 4.0159),
    (47.898, 0.3581245, None),
    (146.2148, 2.402521, 4.0159),
    (15.72048, 0.4595021, None),  # 10
    (-13.73784, 0.3845466, 4.0159),
    (-6.854572, 2.022597, None),
    (855.4531, 2.067545, 4.0159),
    (-21.05445, 0.07877675, None),
    (6793.881, 10.0609, 4.0159),  # 15
    (INF, 12.2791, 4.0159),
    (-21.67682, 0.2, None),
    (55.27044, 1.082979, 4.0159),
    (21.05387, 1.347465, None),
    (INF, 45.0, 4.0159),  # 20
    (INF, 0.0, None),
    (INF, 2.0, 4.0159),
    (-50.7869, 0.2, None),
    (50.7869, 2.0, 4.0159),
    (INF, 0.0, None),  # 25
    (INF, 45.0, 4.0159),
    (INF, 1.347465, None),
    (-21.05387, 1.082979, 4.0159),
    (-55.27044, 0.2, None),
    (21.67682, 12.2791, 4.0159),  # 30
    (INF, 12.2791, 4.0159),
    (-21.67682, 0.2, None),
    (55.27044, 1.082979, 4.0159),
    (21.05387, 1.347465, None),
    (INF, 45.0, 4.0159),  # 35
    (INF, 0.0, None),
    (INF, 2.0, 4.0159),
    (-50.7869, 0.2, None),
    (50.7869, 2.0, 4.0159),
    (INF, 0.0, None),  # 40
    (INF, 45.0, 4.0159),
    (INF, 1.347465, None),
    (-21.05387, 1.082979, 4.0159),
    (-55.27044, 0.2, None),
    (21.67682, 12.2791, 4.0159),  # 45
    (INF, 12.2791, 4.0159),
    (-21.67682, 0.2, None),
    (55.27044, 1.082979, 4.0159),
    (21.05387, 1.347465, None),
    (INF, 45.0, 4.0159),  # 50
    (INF, 0.0, None),
    (INF, 2.0, 4.0159),
    (-50.7869, 0.2, None),
    (50.7869, 2.0, 4.0159),
    (INF, 0.0, None),  # 55
    (INF, 45.0, 4.0159),
    (INF, 1.347465, None),
    (-21.05387, 1.082979, 4.0159),
    (-55.27044, 0.2, None),
    (21.67682, 5.0, 4.0159),  # 60
    (53.0202, 7.190098, 4.0159),
    (-1181.617, 20.0, 4.0159),
    (100.0, 4.0, None),
    (220.3955, 35.78447, 4.0159),
    (-65.86031, 4.0, None),  # 65
    (39.62417, 2.0, 4.0159),
    (59.62065, 50.0, None),  # 67
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5833596A/table-1")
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
