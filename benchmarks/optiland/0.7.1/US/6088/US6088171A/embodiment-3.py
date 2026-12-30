"""Lithography lens for 193 nm, NA 0.6, 1/4, of quartz and fluorite, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1934  # um
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 103.390978  # of the object

ROWS = [  # radius, thickness, index
    (-453.18731, 17.0, 1.56019),  # 1
    (370.52697, 13.613089, None),
    (710.84358, 26.0, 1.56019),
    (-350.782, 1.0, None),
    (367.53957, 28.0, 1.56019),  # 5
    (-567.4754, 1.0, None),
    (289.50734, 29.0, 1.56019),
    (-899.09021, 1.0, None),
    (199.45895, 23.0, 1.56019),
    (103.612, 15.764153, None),  # 10
    (188.56105, 25.8, 1.56019),
    (-574.20881, 4.242446, None),
    (3000.0, 16.61684, 1.56019),
    (118.18165, 21.762847, None),
    (-336.11504, 15.0, 1.56019),  # 15
    (161.39927, 25.871656, None),
    (-120.57109, 15.0, 1.56019),
    (INF, 33.99581, None),
    (-2985.44349, 36.97923, 1.56019),
    (-150.1055, 11.68359, None),  # 20
    (-122.25791, 28.0, 1.56019),
    (-204.992, 1.0, None),
    (INF, 29.24, 1.56019),
    (-312.57215, 1.0, None),
    (965.45342, 27.0, 1.56019),  # 25
    (-643.40298, 1.0, None),
    (258.6745, 39.0, 1.50138),
    (-2967.14698, 1.0, None),
    (246.35328, 35.6, 1.50138),
    (-2970.04481, 1.0, None),  # 30
    (INF, 24.0, 1.56019),
    (157.63171, 10.667015, None),
    (234.15227, 17.0, 1.56019),
    (157.6618, 32.592494, None),
    (-200.72428, 15.0, 1.56019),  # 35
    (432.89447, 37.939196, None),
    (INF, 24.4, None),
    (-175.71116, 17.0, 1.56019),
    (-2985.98357, 1.0, None),
    (-2985.997, 35.5, 1.50138),  # 40
    (-189.63629, 1.0, None),
    (-3000.0, 24.4, 1.56019),
    (-350.29744, 1.0, None),
    (362.38815, 46.5, 1.50138),
    (-361.31567, 10.87, None),  # 45
    (-251.97148, 23.0, 1.56019),
    (-662.28158, 1.0, None),
    (238.987, 38.1, 1.50138),
    (1994.63265, 1.0, None),
    (211.51173, 33.4, 1.50138),  # 50
    (720.0, 1.0, None),
    (129.92966, 46.0, 1.50138),
    (669.85166, 2.783304, None),
    (970.74182, 19.986222, 1.56019),
    (78.2021, 6.273142, None),  # 55
    (86.12755, 32.522737, 1.56019),
    (230.0, 2.86248, None),
    (232.22064, 44.183443, 1.56019),
    (350.03691, 19.466219, None),  # 59
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6088171A/embodiment-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
