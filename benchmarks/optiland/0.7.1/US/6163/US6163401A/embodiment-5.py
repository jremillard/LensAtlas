"""Relay lens chain for rigid endoscopes, fifth embodiment. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it
DISTANCE = 4.0  # of the object

ROWS = [  # radius, thickness, index
    (21.3588, 48.0, 1.6968),  # 1
    (-30.0463, 1.0, None),
    (97.2779, 4.0, 1.6968),
    (-97.2779, 1.0, None),
    (30.0463, 48.0, 1.6968),  # 5
    (-21.3588, 4.0, None),
    (INF, 4.0, None),
    (21.3588, 48.0, 1.6968),
    (-30.0463, 1.0, None),
    (97.2779, 4.0, 1.6968),  # 10
    (-97.2779, 1.0, None),
    (30.0463, 48.0, 1.6968),
    (-21.3588, 4.0, None),
    (INF, 4.0, None),
    (20.5, 48.0239, 1.6968),  # 15
    (-8.6889, 1.0, 1.78472),
    (-19.8229, 0.5, None),
    (INF, 0.5, None),
    (19.8229, 1.0, 1.78472),
    (8.6889, 48.0239, 1.6968),  # 20
    (-20.5, 4.0, None),
    (INF, 0.0, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6163401A/embodiment-5")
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
print(json.dumps(out))
