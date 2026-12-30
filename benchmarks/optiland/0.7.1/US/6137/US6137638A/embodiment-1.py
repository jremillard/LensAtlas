"""Zoom projection lens, 12 elements, 34.08 to 42.6 mm, f/2.02 to 2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d11, d14
    1: (21.054, 3.534, 9.821, 7.978),
    2: (15.562, 8.162, 13.153, 5.51),
    3: (10.544, 11.016, 17.15, 3.676),
}


def rows(d5, d8, d11, d14):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (77.672, 2.3, 1.58913),  # 1
        (25.66, 7.89, None),
        (-2206.735, 2.5, 1.56732),
        (25.634, 7.4, 1.7859),
        (62.369, d5, None),  # 5
        (75.157, 7.4, 1.8045),
        (-45.376, 2.1, 1.84666),
        (-188.221, d8, None),
        (69.446, 4.3, 1.7725),
        (-145.46, 5.1, None),  # 10
        (INF, d11, None),
        (-41.536, 2.1, 1.54814),
        (23.255, 3.7, 1.84666),
        (40.319, d14, None),
        (-171.45, 2.3, 1.84666),  # 15
        (31.065, 11.1, 1.58913),
        (-46.39, 0.2, None),
        (111.623, 5.5, 1.62041),
        (-111.623, 0.2, None),
        (50.969, 6.4, 1.62299),  # 20
        (1567.768, 5.0, None),
        (INF, 30.0, 1.5168),
        (INF, 6.158, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6137638A/embodiment-1")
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
