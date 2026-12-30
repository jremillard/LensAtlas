"""Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1934  # um
STOP = 30
EPD = 1.0  # no value depends on it
DISTANCE = 69.317  # of the object

ROWS = [  # radius, thickness, index
    (-241.215, 30.21, 1.56019),  # 1
    (-192.915, 0.992, None),
    (-203.766, 18.19, 1.50138),
    (888.211, 44.298, None),
    (1065.344, 33.409, 1.56019),  # 5
    (-432.641, 0.5, None),
    (2789.031, 25.0, 1.56019),
    (-473.262, 0.5, None),
    (475.495, 22.0, 1.56019),
    (301.189, 8.463, None),  # 10
    (412.538, 27.926, 1.56019),
    (-861.774, 130.0, None),
    (INF, -50.075, "mirror"),
    (-838.94, -17.871, 1.50138),
    (-214.86, -11.842, None),  # 15
    (-2242.134, -20.0, 1.56019),
    (-208.41, -25.0, None),
    (INF, -180.0, 1.56019),
    (INF, -2.0, None),
    (INF, -12.0, 1.56019),  # 20
    (INF, -10.0, None),
    (699.953, 10.0, "mirror"),
    (INF, 12.0, 1.56019),
    (INF, 2.0, None),
    (INF, 90.0, 1.56019),  # 25
    (INF, -90.0, "mirror"),
    (INF, -2.0, None),
    (INF, -10.0, 1.56019),
    (INF, -25.0, None),
    (INF, -25.0, None),  # 30
    (294.701, -15.0, 1.56019),
    (-617.167, -0.5, None),
    (-610.392, -40.411, 1.50138),
    (177.447, -0.85, None),
    (175.279, -17.0, 1.56019),  # 35
    (-432.375, -2.395, None),
    (-515.718, -41.031, 1.50138),
    (249.959, -0.5, None),
    (-540.929, -25.465, 1.50138),
    (1034.968, -0.5, None),  # 40
    (-225.345, -30.014, 1.50138),
    (-870.019, -0.503, None),
    (-157.845, -44.222, 1.50138),
    (-1273.53, -0.5, None),
    (-1267.133, -18.0, 1.56019),  # 45
    (-342.866, -0.5, None),
    (-128.815, -36.728, 1.50138),
    (-1917.391, -0.728, None),
    (-2288.628, -15.129, 1.56019),
    (-74.28, -6.241, None),  # 50
    (-94.414, -35.27, 1.50138),
    (-332.716, -0.5, None),
    (-197.634, -27.127, 1.56019),
    (-560.29, -1.0, None),
    (INF, -3.0, 1.56019),  # 55
    (INF, -1.0, None),
    (INF, -3.0, 1.56019),
    (INF, -16.0, None),  # 58
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5771125A/embodiment-1")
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
