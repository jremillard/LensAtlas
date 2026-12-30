"""Catadioptric lithography lens for 193 nm, 4 times smaller, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 42
EPD = 1.0  # no value depends on it
DISTANCE = 70.0  # of the object

ROWS = [  # radius, thickness, index
    (287.144, 40.0, 1.50138),  # 1
    (-654.578, 37.388, None),
    (-468.588, 0.0, 1.56019),
    (INF, 0.0, 1.56019),
    (INF, 30.0, 1.56019),  # 5
    (287.602, 142.483, None),
    (857.263, 40.0, 1.50138),
    (-432.301, 180.698, None),
    (435.998, 15.054, 1.56019),
    (189.589, 0.582, None),  # 10
    (190.208, 44.37, 1.50138),
    (332.634, 473.491, None),
    (-260.582, 18.637, 1.56019),
    (-871.619, 12.373, None),
    (-403.741, -12.373, "mirror"),  # 15
    (-871.619, -18.637, 1.56019),
    (-260.582, -473.491, None),
    (332.634, -44.37, 1.50138),
    (190.208, -0.582, None),
    (189.589, -15.054, 1.56019),  # 20
    (435.998, -180.698, None),
    (-432.301, -40.0, 1.50138),
    (857.263, -212.483, None),
    (-629.618, -31.363, 1.56019),
    (-233.002, -2.276, None),  # 25
    (-287.383, -42.592, 1.50138),
    (463.496, -4.51, None),
    (270.938, -19.747, 1.56019),
    (-412.821, -0.1, None),
    (-330.735, -40.0, 1.50138),  # 30
    (472.146, -318.76, None),
    (-2677.458, -31.408, 1.56019),
    (-688.5, -25.291, None),
    (-4988.43, -50.51, 1.56019),
    (1637.698, -28.9, None),  # 35
    (-1228.746, -31.614, 1.56019),
    (7885.189, -90.532, None),
    (-758.557, -35.419, 1.56019),
    (-7544.784, -165.679, None),
    (-529.077, -46.464, 1.56019),  # 40
    (-1873.024, -72.938, None),
    (INF, -94.928, None),
    (-244.291, -52.0, 1.56019),
    (-1787.759, -30.111, None),
    (550.963, -27.0, 1.56019),  # 45
    (1507.41, -1.0, None),
    (-333.138, -37.0, 1.56019),
    (-14215.066, -1.0, None),
    (-159.422, -69.511, 1.56019),
    (-111.897, -6.929, None),  # 50
    (-124.699, -40.0, 1.50138),
    (-526.178, -6.431, None),
    (1849.537, -18.0, 1.56019),
    (-1103.833, -0.1, None),
    (-243.096, -30.0, 1.56019),  # 55
    (INF, -15.0, None),  # 56
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691802A/table-3")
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
