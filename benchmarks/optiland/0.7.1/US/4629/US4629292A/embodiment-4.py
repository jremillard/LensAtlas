"""Zoom lens, 12 elements, 71.7 to 204 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d21
    1: (2.268, 27.564, 20.376, 52.731747),
    2: (30.238, 17.77, 2.2, 53.185022),
    3: (46.82, 1.249, 2.138, 54.498282),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (171.568, 2.5, 1.76812),  # 1
        (73.817, 6.5, 1.58913),
        (-925.039, 0.2, None),
        (91.728, 5.0, 1.58913),
        (4098.14, d5, None),  # 5
        (-296.48, 3.6, 1.84666),
        (-38.434, 1.5, 1.713),
        (51.623, 3.8, None),
        (-44.924, 1.5, 1.6968),
        (321.94, d10, None),  # 10
        (110.569, 6.1, 1.56883),
        (-29.017, 1.5, 1.7552),
        (-53.653, d13, None),
        (34.525, 6.0, 1.56883),
        (2109.995, 5.61, None),  # 15
        (-119.345, 1.97, 1.80518),
        (190.289, 25.96, None),
        (98.76, 4.93, 1.58144),
        (-67.111, 8.81, None),
        (-26.478, 1.97, 1.713),  # 20
        (-59.678, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4629292A/embodiment-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
