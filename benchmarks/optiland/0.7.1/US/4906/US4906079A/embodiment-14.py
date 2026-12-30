"""Zoom lens, 11 elements, 9.3127 to 26.144 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.47  # no value depends on it

POSITIONS = {  # d4, d8, d10, d27
    1: (0.6, 0.697, 16.541, 0.2429157),
    2: (9.3, 1.279, 7.259, 0.2426232),
    3: (16.507, 0.5, 0.832, 0.2424784),
}


def rows(d4, d8, d10, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (24.2862, 1.75, 1.84666),  # 1
        (19.3341, 0.7, None),
        (21.2814, 6.3, 1.6968),
        (243.9029, d4, None),
        (42.3398, 0.9, 1.6968),  # 5
        (8.9825, 4.2, None),
        (-21.9765, 1.0, 1.6968),
        (32.2503, d8, None),
        (21.3499, 2.6, 1.84666),
        (-194.8388, d10, None),  # 10
        (INF, 2.5, None),
        (31.9542, 2.8, 1.7725),
        (-33.1146, 0.75, None),
        (-15.9754, 1.2, 1.84666),
        (-44.5166, 4.2974, None),  # 15
        (-75.925, 1.2, 1.84666),
        (32.822, 1.1, None),
        (929.0165, 2.7, 1.6968),
        (-25.4942, 0.15, None),
        (39.6975, 4.5, 1.6968),  # 20
        (-26.4889, 0.0, None),
        (25.8811, 2.5, 1.6968),
        (83.5812, 11.0, None),
        (INF, 5.1, 1.54771),
        (INF, 1.5, None),  # 25
        (INF, 1.3, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4906079A/embodiment-14")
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


out = {}
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
