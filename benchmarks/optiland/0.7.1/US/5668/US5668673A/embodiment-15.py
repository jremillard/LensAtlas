"""Catadioptric lithography lens for 217 nm, 4 times smaller, NA 0.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.217  # um
STOP = 19  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 183.527  # of the object

ROWS = [  # radius, thickness, index
    (INF, 37.138, 1.53126),  # 1
    (-339.043, 0.5, None),
    (256.545, 17.073, 1.53126),
    (429.175, 155.427, None),
    (314.37, 15.0, 1.53126),  # 5
    (154.417, 504.109, None),
    (-236.577, 20.0, 1.48295),
    (-369.351, 266.233, None),
    (-799.568, -266.233, "mirror"),
    (-369.351, -20.0, 1.48295),  # 10
    (-236.577, -491.46, None),
    (-216.826, -35.0, 1.53126),
    (-536.198, -34.164, None),
    (-1123.93, -15.0, 1.48295),
    (-199.354, -119.805, None),  # 15
    (1488.012, -21.214, 1.53126),
    (1000.0, -880.0, None),
    (1143.371, 802.383, "mirror"),
    (222.215, 22.128, 1.48295),
    (-929.491, 0.5, None),  # 20
    (-1000.0, 7.5, 1.53126),
    (1221.49, 0.5, None),
    (116.974, 36.073, 1.48295),
    (1474.68, 7.516, None),
    (-407.993, 19.063, 1.53126),  # 25
    (852.73, 0.782, None),
    (1302.01, 19.232, 1.48295),
    (-376.27, 0.5, None),
    (145.377, 45.0, 1.53126),
    (66.088, 1.158, None),  # 30
    (71.786, 40.0, 1.48295),
    (2939.734, 15.769, None),  # 32
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668673A/embodiment-15")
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
