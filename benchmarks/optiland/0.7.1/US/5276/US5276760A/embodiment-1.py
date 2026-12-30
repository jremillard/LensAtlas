"""Zoom lens, 11 elements, -112.213 to 12.534 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.19  # no value depends on it
DISTANCE = 0.37103  # of the object

POSITIONS = {  # d14, d17, d20, d32
    1: (2.998, 1.653, 13.171, 0.9340019),
    2: (0.543, 8.186, 9.094, 0.9219999),
    3: (3.061, 12.259, 2.503, 0.8954269),
}


def rows(d14, d17, d20, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (INF, 0.371, 1.51633),  # 1
        (INF, 0.6957, None),
        (INF, 0.5566, 1.51633),
        (INF, 0.0557, None),
        (-56.3034, 0.9276, 1.51823),  # 5
        (-3.061, 0.2876, None),
        (5.2891, 1.0203, 1.6223),
        (-5.2891, 0.5102, None),
        (-6.6981, 0.8255, 1.74),
        (2.2299, 1.6882, 1.53256),  # 10
        (-8.9094, 2.1984, None),
        (-17.3922, 1.3728, 1.53256),
        (-5.1963, 0.4545, None),
        (INF, d14, None),
        (15.0751, 3.6083, 1.51633),  # 15
        (-15.0751, 1.8552, 1.5927),
        (INF, d17, None),
        (-50.4188, 0.9276, 1.6968),
        (3.8383, 1.3914, 1.834),
        (7.1823, d20, None),  # 20
        (18.8448, 2.7828, 1.6968),
        (-7.5607, 0.9276, 1.834),
        (-25.0522, 17.8838, None),
        (INF, 1.8552, None),
        (INF, 20.3141, 1.54869),  # 25
        (INF, 0.0928, None),
        (INF, 0.9276, 1.52287),
        (INF, 5.4727, None),
        (INF, 1.3914, 1.51633),
        (INF, 10.1014, None),  # 30
        (INF, 0.371, 1.51633),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5276760A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_III"] = focal_length(build(table[17:20]))
lens = build(table, distance=DISTANCE)
out["m_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["m_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["m_3"] = magnification(lens)
out["f_IV"] = None  # this program cannot calculate it
print(json.dumps(out))
