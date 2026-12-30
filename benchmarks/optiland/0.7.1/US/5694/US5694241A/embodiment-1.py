"""Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1934  # um
STOP = 32
EPD = 1.0  # no value depends on it
DISTANCE = 79.857  # of the object

ROWS = [  # radius, thickness, index
    (-311.138, 27.0, 1.56019),  # 1
    (-271.921, 0.5, None),
    (237.26, 30.0, 1.50138),
    (610.698, 117.712, None),
    (INF, 170.0, 1.56019),  # 5
    (INF, 314.541, None),
    (-201.381, 20.0, 1.56019),
    (-994.854, 94.34, None),
    (-381.239, -94.34, "mirror"),
    (-994.854, -20.0, 1.56019),  # 10
    (-201.381, -314.541, None),
    (INF, -170.0, 1.56019),
    (INF, -2.218, None),
    (-1206.774, -35.0, 1.50138),
    (297.899, -5.0, None),  # 15
    (285.664, -20.0, 1.56019),
    (375.528, -44.302, None),
    (-378.397, -15.0, 1.56019),
    (-282.214, -134.601, None),
    (-516.078, -20.0, 1.56019),  # 20
    (-371.665, -5.0, None),
    (-585.552, -30.0, 1.50138),
    (627.032, -562.158, None),
    (-2779.3, -45.6, 1.50138),
    (298.39, -12.0, None),  # 25
    (263.463, -17.1, 1.56019),
    (369.388, -0.57, None),
    (-477.301, -45.6, 1.56019),
    (-3437.574, -20.0, None),
    (443.088, -29.667, 1.56019),  # 30
    (-8075.675, -276.226, None),
    (INF, -47.749, None),
    (1076.2, -39.937, 1.56019),
    (458.143, -1.14, None),
    (-337.836, -39.9, 1.50138),  # 35
    (1801.6, -0.57, None),
    (-290.085, -40.0, 1.50138),
    (28919.47, -9.6, None),
    (801.91, -19.0, 1.56019),
    (-321.339, -0.57, None),  # 40
    (-156.673, -47.5, 1.50138),
    (2500.0, -1.14, None),
    (2000.0, -19.0, 1.56019),
    (-136.158, -11.0, None),
    (-198.569, -30.0, 1.56019),  # 45
    (-11265.58, -0.57, None),
    (-175.348, -57.0, 1.56019),
    (-113.028, -4.0, None),
    (-100.548, -68.4, 1.56019),
    (-5285.724, -15.333, None),  # 50
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5694241A/embodiment-1")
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
