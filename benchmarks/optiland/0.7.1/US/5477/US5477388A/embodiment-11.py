"""Camera lens, 10 elements, 100 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    2: (-0.473, 4.7689e-08, 0.0),
    13: (0.0, 2.1013e-08, -2.6774e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (166.398, 10.0, 1.6968),  # 1
    (50.119, 35.0, None),
    (226.84, 12.5, 1.62041),
    (75.799, 70.833, 1.7495),
    (-798.914, 3.0, None),  # 5
    (607.693, 7.5, 1.7495),
    (77.846, 25.0, 1.713),
    (-1430.331, 29.167, None),
    (317.55, 8.333, 1.75692),
    (164.697, 10.417, None),  # 10
    (-1178.677, 25.833, 1.64006),
    (-64.71, 7.5, 1.7552),
    (-129.205, 0.833, None),
    (-392.316, 12.5, 1.7481),
    (-158.645, 0.833, None),  # 15
    (48325.827, 12.5, 1.6968),
    (-370.156, 158.342, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5477388A/embodiment-11")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
