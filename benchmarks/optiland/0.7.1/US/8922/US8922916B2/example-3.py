"""Magnifying endoscope objective, 9 elements, 1 to 1.58 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d9, d10, d13
    1: (0.957, 0.135, 0.109, 1.195),
    2: (0.211, 0.88, 0.948, 0.356),
}


def rows(d7, d9, d10, d13):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (7.285, 0.328, 1.883),  # 1
        (0.821, 0.469, None),
        (INF, 0.219, 1.6889),
        (INF, 0.157, None),
        (-8.811, 0.255, 1.9108),  # 5
        (0.855, 0.885, 1.4388),
        (-1.102, d7, None),
        (3.929, 0.483, 1.4875),
        (-1.343, d9, None),
        (INF, d10, None),  # 10
        (INF, 0.548, 1.8052),
        (-0.602, 0.219, 1.9108),
        (3.112, d13, None),
        (1.563, 0.985, 1.5182),
        (-8.442, 0.145, None),  # 15
        (4.482, 0.91, 1.4388),
        (-1.06, 0.291, 1.9229),
        (-2.966, 0.892, None),
        (INF, 2.331, 1.5592),
        (INF, 0.219, 1.5163),  # 20
        (INF, 0.0, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8922916B2/example-3")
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
print(json.dumps(out))
