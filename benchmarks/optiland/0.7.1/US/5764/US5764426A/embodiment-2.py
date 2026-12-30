"""Zoom lens for reproduction, magnification -0.1890 to -0.3780. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 12
EPD = 1.0  # no value depends on it
DISTANCE = 2.0  # of the object

POSITIONS = {  # d2, d6, d16, d18
    1: (233.0212, 28.9529, 24.5754, 1.199737),
    2: (237.9157, 14.7269, 33.9067, 1.199624),
    3: (232.9998, 1.8, 51.7493, 1.199009),
}


def rows(d2, d6, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 3.0, 1.52428),  # 1
        (INF, d2, None),
        (-774.2855, 1.2, 1.80832),
        (30.6267, 5.0, None),
        (37.3384, 3.4, 1.72311),  # 5
        (130.2154, d6, None),
        (54.7353, 2.5, 1.80832),
        (-78.2626, 0.1, None),
        (20.7766, 7.25, 1.49926),
        (-38.2768, 2.0, 1.81184),  # 10
        (22.6357, 4.0, None),
        (INF, 11.0, None),
        (-416.0174, 3.0, 1.80832),
        (-33.5784, 15.5, None),
        (-21.657, 1.5, 1.62286),  # 15
        (-56.6042, d16, None),
        (INF, 0.8, 1.52428),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5764426A/embodiment-2")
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
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["magnification_3"] = magnification(lens)
out["image_3"] = focus(lens)
print(json.dumps(out))
