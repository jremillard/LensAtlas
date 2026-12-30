"""Camera lens, 11 elements, 294 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d14, d20
    1: (INF, 5.0165, 15.8316, 114.25564),
    2: (2229.1145, 15.903, 4.9451, 114.255508),
}


def rows(d9, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (117.164, 14.4, 1.49782),  # 1
        (13032.974, 1.8, None),
        (116.641, 16.8, 1.49782),
        (-416.673, 4.1, None),
        (-336.065, 4.7, 1.7495),  # 5
        (424.016, 33.5998, None),
        (83.576, 3.5, 1.6968),
        (39.318, 13.9, 1.48749),
        (184.818, d9, None),
        (-9945.0, 6.6, 1.80384),  # 10
        (-79.352, 2.3, 1.56384),
        (101.693, 4.6, None),
        (-144.133, 2.3, 1.6516),
        (69.797, d14, None),
        (153.126, 7.6, 1.5186),  # 15
        (-63.142, 2.5, None),
        (-50.501, 2.3, 1.80518),
        (-260.388, 8.7, None),
        (-512.873, 5.4, 1.74077),
        (-67.461, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5323270A/embodiment-9")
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
