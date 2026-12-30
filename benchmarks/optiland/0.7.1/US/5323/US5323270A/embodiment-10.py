"""Camera lens, 10 elements, 392.3 mm, f/3.6. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d13, d19
    1: (INF, 40.1391, 29.1828, 152.904689),
    2: (3159.0217, 53.3498, 15.9721, 152.904291),
}


def rows(d8, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (154.626, 17.0, 1.49782),  # 1
        (-450.322, 0.1, None),
        (155.975, 16.6, 1.49782),
        (-1200.804, 10.1, None),
        (-343.155, 5.2, 1.75692),  # 5
        (365.182, 30.6654, None),
        (556.699, 3.5, 1.49782),
        (-2128.032, d8, None),
        (-550.0, 5.7, 1.79504),
        (-74.26, 2.5, 1.6935),  # 10
        (500.868, 3.8, None),
        (-215.246, 2.5, 1.6935),
        (88.051, d13, None),
        (-395.116, 7.6, 1.49782),
        (-59.883, 2.5, None),  # 15
        (-63.588, 2.3, 1.80458),
        (-99.507, 2.6, None),
        (-404.339, 5.4, 1.74),
        (-130.987, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5323270A/embodiment-10")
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
