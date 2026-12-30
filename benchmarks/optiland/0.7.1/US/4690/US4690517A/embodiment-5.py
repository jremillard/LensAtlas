"""Wide-angle lens, 12 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (193.628, 27.451, 1.59319),  # 1
    (495.588, 0.49, None),
    (134.804, 6.373, 1.7495),
    (53.431, 19.608, None),
    (94.608, 6.373, 1.717),  # 5
    (50.49, 18.627, None),
    (377.451, 17.157, 1.74443),
    (53.922, 32.353, 1.62606),
    (INF, 0.49, None),
    (168.137, 4.902, 1.6935),  # 10
    (72.549, 17.157, 1.68893),
    (-514.706, 5.882, None),
    (-500.351, 11.765, 1.56384),
    (-76.961, 17.157, None),
    (-100.0, 20.098, 1.7481),  # 15
    (-75.0, 5.392, 1.78472),
    (248.53, 3.922, None),
    (-392.157, 11.275, 1.67025),
    (-90.686, 0.49, None),
    (357.843, 13.235, 1.56384),  # 20
    (-132.401, 186.05523, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4690517A/embodiment-5")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
