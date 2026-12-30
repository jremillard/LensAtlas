"""Camera lens, 9 elements, 392 mm, f/3.6. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d10, d15, d19
    1: (INF, 27.0818, 18.3338, 95.96077),
    2: (3200.9989, 40.0572, 5.3584, 95.960168),
}


def rows(d10, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (204.548, 11.8, 1.49782),  # 1
        (-933.163, 1.0, None),
        (137.181, 16.6, 1.49782),
        (-741.847, 4.1, None),
        (-602.191, 5.2, 1.7495),  # 5
        (378.609, 52.18, None),
        (122.943, 3.5, 1.76684),
        (68.55, 2.0, None),
        (67.73, 10.4, 1.4645),
        (506.871, d10, None),  # 10
        (-536.039, 5.7, 1.6727),
        (-89.868, 2.5, 1.5168),
        (122.103, 3.85, None),
        (-216.174, 2.5, 1.54739),
        (88.049, d15, None),  # 15
        (228.492, 5.7, 1.5168),
        (-123.591, 56.5, None),
        (INF, 2.0, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5323270A/embodiment-2")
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
