"""Camera lens, 4 elements, 1 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.6365, -1.5092, -10.942, 186.24, -1475.6),
    2: (-9.0362, -7.7547, 72.177, -254.81, 914.76),
    6: (-2.8329, -5.1685, 9.8121, -31.364, -867.43),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-0.9178, 0.18816, 1.9068),  # 1
    (-0.502, 0.18946, None),
    (-0.4312, 0.08624, 1.84666),
    (0.8332, 0.00928, None),
    (1.4917, 0.32928, 1.75512),  # 5
    (-0.4, 1.14785, None),
    (INF, 0.0784, 1.5168),
    (INF, 0.0002498112, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6724547B2/example-1")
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
