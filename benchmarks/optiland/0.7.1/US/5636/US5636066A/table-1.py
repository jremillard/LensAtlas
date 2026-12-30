"""Lithography lens for 193 nm with one concave mirror, 4 times smaller, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 22  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2.2  # of the object

ROWS = [  # radius, thickness, index
    (35.81, 8.0, 1.561),  # 1
    (59.46, 12.6, None),
    (356.73, 6.0, 1.561),
    (30.2, 11.7, None),
    (41.51, 8.0, 1.561),  # 5
    (-300.87, 7.3, None),
    (-79.79, 6.0, 1.561),
    (50.6, 221.9, None),
    (-110.93, 10.0, 1.561),
    (-226.62, 6.0, None),  # 10
    (-126.76, -6.0, "mirror"),
    (-226.62, -10.0, 1.561),
    (-110.93, -119.9, None),
    (31.41, -8.0, 1.561),
    (28.37, -1.0, None),  # 15
    (76.17, -6.0, 1.561),
    (38.1, -1.0, None),
    (-130.38, -8.0, 1.561),
    (122.63, -1.0, None),
    (-76.08, -9.4, 1.561),  # 20
    (-61.43, -34.9, None),
    (-172.92, -8.0, 1.561),
    (139.74, -1.0, None),
    (-148.11, -8.0, 1.561),
    (277.55, -2.6, None),  # 25
    (68.13, -7.5, 1.561),
    (144.78, -0.3, None),
    (-111.88, -11.0, 1.561),
    (244.49, -0.5, None),
    (-78.03, -11.0, 1.561),  # 30
    (-335.3, -5.0, None),
    (89.48, -9.0, 1.561),
    (178.22, -3.0, None),
    (-61.88, -8.0, 1.561),
    (734.75, -5.0, None),  # 35
    (-47.13, -6.0, 1.561),
    (-22.27, -2.0, None),
    (-26.01, -8.5, 1.561),
    (-208.27, -3.0, None),
    (-18.76, -5.0, 1.561),  # 40
    (-15.39, -11.9, None),  # 41
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5636066A/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
