"""Lithography lens for 248 nm with two concave mirrors, 5 times smaller, NA 0.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 29  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 121.4  # of the object

ROWS = [  # radius, thickness, index
    (767.44, 15.0, 1.508327),  # 1
    (163.77, 4.0, None),
    (166.54, 25.0, 1.508327),
    (-505.97, 0.5, None),
    (233.77, 18.0, 1.508327),  # 5
    (149.4, 6.5, None),
    (166.94, 23.5, 1.508327),
    (469.37, 298.5, None),
    (606.7, 15.0, 1.508327),
    (238.92, 20.0, None),  # 10
    (-359.02, 30.0, 1.508327),
    (-210.62, 100.0, None),
    (3003.74, 30.0, 1.508327),
    (-689.22, 9.5, None),
    (-329.44, 20.0, 1.508327),  # 15
    (-896.85, 1.5, None),
    (306.66, 30.0, 1.508327),
    (1333.63, 447.0, None),
    (-414.75, 17.0, 1.508327),
    (-1772.13, 12.0, None),  # 20
    (-427.51, -12.0, "mirror"),
    (-1772.13, -17.0, 1.508327),
    (-414.75, -652.6, None),
    (440.69, -17.0, 1.508327),
    (2852.06, -12.0, None),  # 25
    (416.58, 12.0, "mirror"),
    (2852.06, 17.0, 1.508327),
    (440.69, 432.6, None),
    (289.73, 30.0, 1.467845),
    (-246.7, 3.5, None),  # 30
    (-193.54, 10.0, 1.508327),
    (-599.6, 0.5, None),
    (144.65, 20.0, 1.467845),
    (1180.27, 0.5, None),
    (94.98, 32.0, 1.467845),  # 35
    (342.58, 2.9, None),
    (1588.35, 12.0, 1.508327),
    (61.18, 3.0, None),
    (60.4, 27.0, 1.467845),
    (-523.49, 2.5, None),  # 40
    (-217.42, 12.0, 1.508327),
    (-620.7, 2.0, None),
    (62.05, 18.0, 1.467845),
    (-518.54, 2.0, None),
    (-653.52, 10.0, 1.508327),  # 45
    (600.35, 12.0, None),  # 46
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5636066A/table-4")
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
