"""Lithography lens with a concave mirror and two images for 193 nm, NA 0.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 48
EPD = 1.0  # no value depends on it
DISTANCE = 34.6  # of the object

ROWS = [  # radius, thickness, index
    (107.95, 30.0, 1.561),  # 1
    (93.49, 60.0, None),
    (-64.39, 30.0, 1.561),
    (-80.34, 31.2, None),
    (1879.66, 42.0, 1.561),  # 5
    (-234.73, 7.2, None),
    (1112.81, 30.0, 1.561),
    (-209.18, 6.0, None),
    (655.92, 13.5, 1.561),
    (129.99, 37.5, None),  # 10
    (-80.54, 12.0, 1.561),
    (-161.37, 9.0, None),
    (212.17, 36.0, 1.561),
    (-235.3, 186.0, None),
    (999.87, 27.0, 1.561),  # 15
    (-175.63, 3.0, None),
    (203.15, 18.0, 1.561),
    (-3006.49, 21.3, None),
    (-94.09, 18.0, 1.561),
    (282.07, 30.6, None),  # 20
    (7834.8, 33.0, 1.561),
    (-111.27, 3.0, None),
    (103.8, 30.0, 1.561),
    (-6760.25, 78.5, None),
    (INF, 82.5, 1.561),  # 25
    (INF, 162.3, None),
    (-76.86, 7.5, 1.561),
    (-189.23, 10.5, None),
    (-126.03, -10.5, "mirror"),
    (-189.23, -7.5, 1.561),  # 30
    (-76.86, -162.3, None),
    (INF, -41.2, 1.561),
    (INF, 0.0, None),
    (INF, -41.2, 1.561),
    (INF, -7.1, None),  # 35
    (-412.21, -18.0, 1.561),
    (151.48, -3.0, None),
    (-90.81, -24.0, 1.561),
    (-422.76, -7.2, None),
    (-1244.69, -9.0, 1.561),  # 40
    (-90.94, -12.0, None),
    (-753.18, -19.2, 1.561),
    (187.5, -29.7, None),
    (-318.3, -18.0, 1.561),
    (383.26, -3.0, None),  # 45
    (-167.48, -18.0, 1.561),
    (2492.32, -27.3, None),
    (113.03, -16.8, 1.561),
    (139.99, -36.6, None),
    (125.26, -24.6, 1.561),  # 50
    (135.38, -1.5, None),
    (454.54, -24.6, 1.561),
    (142.46, -9.0, None),
    (82.96, -18.0, 1.561),
    (107.78, -1.5, None),  # 55
    (-394.38, -30.0, 1.561),
    (157.74, -1.5, None),
    (-63.96, -17.1, 1.561),
    (-47.02, -3.0, None),
    (-47.29, -30.0, 1.561),  # 60
    (-151.47, -1.5, None),
    (-55.43, -11.4, 1.561),
    (-47.29, -19.9, None),  # 63
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5861997A/embodiment-1")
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
