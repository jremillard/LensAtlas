"""Zoom lens, 11 elements, 141.02 to 266.97 mm, f/4 to 4.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d14, d20
    1: (3.72, 52.15, 23.55, 174.20761),
    2: (23.82, 30.6, 17.66, 181.54322),
    3: (34.65, 4.33, 15.16, 199.484588),
}


def rows(d3, d8, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (112.435, 3.5, 1.85501),  # 1
        (56.405, 10.86, 1.70557),
        (-734.742, d3, None),
        (-561.285, 3.0, 1.71615),
        (86.484, 6.71, None),  # 5
        (-91.722, 2.5, 1.51825),
        (82.446, 4.19, 1.85501),
        (265.052, d8, None),
        (172.008, 5.13, 1.69979),
        (-189.836, 0.2, None),  # 10
        (135.748, 4.1, 1.69979),
        (-1798.821, 2.32, None),
        (-115.436, 2.5, 1.70443),
        (-981.089, d14, None),
        (749.469, 2.5, 1.79191),  # 15
        (134.162, 3.34, None),
        (-345.926, 4.13, 1.69979),
        (-104.723, 0.2, None),
        (-370.671, 3.44, 1.69979),
        (-144.238, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5227919A/example-5")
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
