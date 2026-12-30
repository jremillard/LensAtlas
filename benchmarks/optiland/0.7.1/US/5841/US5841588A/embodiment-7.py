"""Zoom lens, 15 elements, 72 to 292 mm, f/4.2 to 5.64. Optiland 0.7.1.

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

POSITIONS = {  # d5, d9, d13, d22, d26
    1: (0.72072, 5.83864, 50.99489, 23.65967, 42.35174),
    2: (27.24305, 15.54781, 20.31159, 18.11147, 65.60872),
    3: (63.99765, 10.98458, 3.37677, 2.85492, 91.96291),
}


def rows(d5, d9, d13, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (215.4811, 2.2, 1.8061),  # 1
        (91.9226, 6.8, 1.49782),
        (-474.6497, 0.4, None),
        (91.3271, 5.8, 1.5168),
        (-6333.1535, d5, None),  # 5
        (-189.4134, 1.7, 1.796681),
        (50.6942, 2.0, None),
        (37.021, 4.6, 1.648311),
        (149.1064, d9, None),
        (-60.0215, 1.5, 1.79631),  # 10
        (48.1105, 1.6, None),
        (58.3502, 4.3, 1.69911),
        (-102.1363, d13, None),
        (-617.4713, 2.0, 1.79631),
        (81.9385, 3.6, 1.51823),  # 15
        (-79.4737, 0.8, None),
        (73.5897, 6.0, 1.64),
        (-33.8537, 1.3, 1.80384),
        (-101.91, 0.8, None),
        (67.3041, 4.1, 1.48749),  # 20
        (-74.1129, 2.0, 1.60342),
        (-187.3444, d22, None),
        (225.6792, 3.0, 1.69911),
        (-66.973, 3.8, None),
        (-57.7477, 1.5, 1.772789),  # 25
        (32.7659, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5841588A/embodiment-7")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
