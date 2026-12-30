"""Lithography lens with a mirror for 193.3 nm, 1:4, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it
DISTANCE = 30.0  # of the object

ROWS = [  # radius, thickness, index
    (536.013, 16.544, 1.56019),  # 1
    (-847.69, 167.282, None),
    (568.928, 15.0, 1.56019),
    (231.891, 0.1, None),
    (168.349, 16.292, 1.56019),  # 5
    (256.785, 178.436, None),
    (-120.385, 15.0, 1.56019),
    (-135.884, 18.008, None),
    (376.915, 15.0, 1.56019),
    (663.107, 63.216, None),  # 10
    (938.059, 15.0, 1.56019),
    (-6973.121, 0.1, None),
    (INF, 150.0, 1.56019),
    (INF, 11.882, None),
    (-325.736, -11.882, "mirror"),  # 15
    (INF, -90.0, 1.56019),
    (INF, 90.0, "mirror"),
    (INF, 2.706, None),
    (-343.777, 9.5, 1.56019),
    (-628.758, 0.1, None),  # 20
    (85.411, 9.5, 1.56019),
    (143.568, 0.329, None),
    (84.172, 9.5, 1.56019),
    (172.975, 0.1, None),
    (106.271, 9.5, 1.56019),  # 25
    (54.694, 6.72, None),
    (76.677, 15.485, 1.56019),
    (1558.617, 5.0, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5638218A/example-2")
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
print(json.dumps(out))
