"""Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1934  # um
STOP = 28
EPD = 1.0  # no value depends on it
DISTANCE = 90.0  # of the object

ROWS = [  # radius, thickness, index
    (-411.733, 27.0, 1.56019),  # 1
    (656.617, 31.742, None),
    (-3741.142, 32.0, 1.56019),
    (-354.176, 0.503, None),
    (-764.495, 25.0, 1.50138),  # 5
    (-984.019, 16.283, None),
    (944.33, 35.0, 1.56019),
    (-311.518, 130.0, None),
    (INF, -70.051, "mirror"),
    (-220.08, -30.0, 1.56019),  # 10
    (-12028.477, -6.273, None),
    (-792.911, -25.0, 1.50138),
    (-182.584, -21.779, None),
    (637.333, -15.0, 1.56019),
    (-192.509, -30.0, None),  # 15
    (INF, -85.0, 1.56019),
    (INF, 85.0, "mirror"),
    (INF, 2.0, None),
    (INF, 12.0, 1.50138),
    (INF, 10.0, None),  # 20
    (-667.9, -10.0, "mirror"),
    (INF, -12.0, 1.56019),
    (INF, -2.0, None),
    (INF, -170.0, 1.56019),
    (INF, -2.0, None),  # 25
    (INF, -12.0, 1.56019),
    (INF, -20.0, None),
    (INF, -30.0, None),
    (212.978, -15.0, 1.56019),
    (1823.089, -0.5, None),  # 30
    (1971.531, -31.131, 1.50138),
    (154.948, -0.651, None),
    (154.191, -15.0, 1.56019),
    (-570.342, -1.857, None),
    (-683.896, -35.283, 1.50138),  # 35
    (240.387, -0.5, None),
    (-3549.019, -23.137, 1.50138),
    (372.821, -0.5, None),
    (-250.881, -28.475, 1.50138),
    (-5813.5, -0.5, None),  # 40
    (-143.799, -42.816, 1.50138),
    (-18731.56, -1.471, None),
    (5653.732, -15.0, 1.56019),
    (-212.945, -0.5, None),
    (-120.884, -37.292, 1.50138),  # 45
    (-353.658, -0.5, None),
    (-266.801, -15.14, 1.56019),
    (-72.574, -5.818, None),
    (-90.591, -34.587, 1.50138),
    (-278.105, -0.5, None),  # 50
    (-186.822, -36.761, 1.56019),
    (-635.651, -15.0, None),  # 52
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5771125A/embodiment-2")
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
