"""Copying lens, 8 elements, 99.99 to 100.07 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d12
    1: (1.239, 1.762, 88.49945),
    2: (1.429, 1.572, 98.74275),
    3: (1.953, 1.048, 129.4372),
}


def rows(d3, d9, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (24.354, 8.432, 1.62541),  # 1
        (-192.942, 2.0, 1.52928),
        (18.122, d3, None),
        (28.298, 1.191, 1.51871),
        (12.406, 3.811, 1.50038),  # 5
        (42.4, 6.67, None),
        (-42.4, 3.811, 1.50038),
        (-12.406, 2.477, 1.51871),
        (-26.607, d9, None),
        (-18.122, 2.0, 1.52928),  # 10
        (192.942, 8.623, 1.62541),
        (-25.363, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4319810A/embodiment-2")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_design"] = focal_length(lens)
print(json.dumps(out))
