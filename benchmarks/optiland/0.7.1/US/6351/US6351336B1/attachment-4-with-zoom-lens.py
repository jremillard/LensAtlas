"""Close-up attachment of three lenses on a zoom lens, object at 180.42 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 24
EPD = 0.63  # no value depends on it
DISTANCE = 180.42  # of the object

POSITIONS = {  # d12, d20, d23, d44
    1: (2.74, 52.29, 2.45, 10.37982),
    2: (36.83, 14.16, 6.49, 10.37035),
    3: (52.18, 3.72, 1.58, 10.35688),
}


def rows(d12, d20, d23, d44):
    """Surfaces 1 to 44: radius, thickness, index."""
    return [
        (152.145, 8.0, 1.58913),  # 1
        (-2100.603, 2.5, 1.68892),
        (121.797, 2.81, None),
        (183.731, 7.51, 1.713),
        (-242.099, 0.26, None),  # 5
        (-1500.0, 2.35, 1.80517),
        (83.0, 12.71, 1.48749),
        (-180.55, 5.23, None),
        (100.1, 7.22, 1.61772),
        (-1650.0, 0.12, None),  # 10
        (59.44, 6.35, 1.74319),
        (170.8, d12, None),
        (101.3, 0.82, 1.8348),
        (14.21, 4.71, None),
        (-114.5, 0.82, 1.80609),  # 15
        (29.08, 2.99, None),
        (22.9, 4.87, 1.84665),
        (-36.14, 0.29, None),
        (-29.7, 0.82, 1.834),
        (46.5, d20, None),  # 20
        (-24.93, 0.82, 1.79951),
        (27.5, 3.42, 1.84665),
        (-1230.0, d23, None),
        (INF, 3.2, None),
        (-141.0, 4.31, 1.51454),  # 25
        (-29.3, 0.12, None),
        (74.1, 4.63, 1.51454),
        (-74.1, 0.19, None),
        (46.0, 7.62, 1.48749),
        (-34.56, 2.0, 1.80609),  # 30
        (505.0, 9.43, None),
        (335.5, 4.55, 1.5168),
        (-47.0, 11.74, None),
        (30.4, 6.45, 1.53172),
        (-30.4, 1.3, 1.834),  # 35
        (23.8, 2.38, None),
        (56.77, 6.37, 1.48749),
        (-18.5, 1.3, 1.79951),
        (-66.05, 0.2, None),
        (68.9, 5.43, 1.51824),  # 40
        (-25.1, 0.0, None),
        (INF, 33.0, 1.58266),
        (INF, 13.2, 1.51633),
        (INF, d44, None),  # 44
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6351336B1/attachment-4-with-zoom-lens")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["m_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = magnification(lens)
print(json.dumps(out))
