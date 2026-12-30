"""Zoom lens, 5 elements, 22.3 to 45.1 mm, f/5.9 to 9.2. Optiland 0.7.1.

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

POSITIONS = {  # d6, d10
    1: (8.13, 6.518053),
    2: (4.0, 26.859057),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-8.526813, -0.0006775195, -2.720918e-06, -4.290919e-07, 5.283378e-10),
    4: (-0.2813456, 4.509014e-06, 7.671375e-06, 1.024648e-07, -2.267622e-11),
    7: (-24.46723, -0.0002315072, 3.615716e-05, -1.25635e-06, 2.303e-08),
    8: (-10.213355, -0.001001088, 3.580379e-05, -1.019483e-06, 9.534009e-09),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-13.874, 0.9, 1.84665),  # 1
        (-25.977, 1.49, None),
        (250.0, 1.2, 1.49023),
        (276.655, 1.04, None),
        (22.3397, 3.4, 1.48749),  # 5
        (-7.537, d6, None),
        (-20.333, 2.23, 1.49023),
        (-11.45, 2.055, None),
        (-5.983, 1.0, 1.713),
        (-37.468, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5991095A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
