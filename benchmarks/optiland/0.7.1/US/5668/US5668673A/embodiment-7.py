"""Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 196.209  # of the object

ROWS = [  # radius, thickness, index
    (-1726.924, 54.622, 1.508385),  # 1
    (-260.643, 0.1, None),
    (214.288, 55.0, 1.508385),
    (-3184.516, 61.226, None),
    (-634.272, 15.0, 1.508385),  # 5
    (142.779, 209.364, None),
    (-324.815, 20.0, 1.508385),
    (-1599.83, 223.38, None),
    (-537.154, -223.38, "mirror"),
    (-1599.83, -20.0, 1.508385),  # 10
    (-324.815, -355.86, None),
    (-286.947, -55.0, 1.508385),
    (1629.963, -101.89, None),
    (165.609, -15.0, 1.508385),
    (-750.059, -20.606, None),  # 15
    (343.901, -39.768, 1.508385),
    (154.033, -630.899, None),
    (962.895, 630.899, "mirror"),
    (149.915, 32.15, 1.467877),
    (-187.485, 0.1, None),  # 20
    (-186.839, 7.0, 1.508385),
    (-727.375, 0.1, None),
    (117.358, 20.864, 1.508385),
    (647.785, 8.591, None),
    (-284.413, 15.45, 1.508385),  # 25
    (193.285, 4.3, None),
    (388.801, 36.187, 1.467877),
    (-216.45, 0.1, None),
    (113.246, 19.238, 1.467877),
    (459.066, 0.1, None),  # 30
    (221.661, 33.854, 1.508385),
    (1502.269, 15.4, None),  # 32
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668673A/embodiment-7")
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
