"""Telephoto lens, 12 elements, 210 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d10, d22
    1: (INF, 25.716, 13.83, 43.600078),
    2: (479.6208, 33.716, 39.948, 43.603613),
}


def rows(d6, d10, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (56.301, 9.5, 1.6968),  # 1
        (9668.693, 3.1, None),
        (42.374, 11.5, 1.62041),
        (68.455, 2.5, None),
        (3944.716, 5.6, 1.72825),  # 5
        (28.393, d6, None),
        (-41.143, 3.9, 1.59551),
        (-48.91, 4.1, None),
        (165.842, 5.0, 1.7335),
        (-76.597, d10, None),  # 10
        (35.545, 1.0, 1.79668),
        (17.78, 1.8, None),
        (32.293, 4.8, 1.59507),
        (-25.322, 1.0, None),
        (-25.59, 1.0, 1.77279),  # 15
        (40.631, 2.75, 1.59507),
        (136.476, 14.29, None),
        (109.029, 1.5, 1.79631),
        (37.535, 10.0, 1.51823),
        (-23.34, 0.1, None),  # 20
        (-87.1, 1.0, 1.78797),
        (83.34, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4392724A/embodiment-6")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
