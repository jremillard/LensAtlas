"""Camera lens, 6 elements, 28.2 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 1.971e-05, 6.8681e-08, -7.3357e-10, 7.89e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.5447, 3.693, 1.6779),  # 1
    (11.9475, 15.687, None),
    (24.4378, 2.61, 1.7725),
    (-88.469, 0.8, 1.63636),
    (55.1463, 1.163, None),  # 5
    (INF, 0.85, None),
    (-64133.6418, 10.197, 1.71736),
    (15.338, 4.279, 1.7725),
    (-27.1236, 16.764, None),
    (-14.2958, 1.65, 1.48749),  # 10
    (-40.8089, 7.378622, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805359A/example-6")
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
