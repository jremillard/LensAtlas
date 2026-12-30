"""Camera lens, 6 elements, 10 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.46079, -7.102e-05, 1.9615e-05, -2.0601e-06, 7.2364e-08),
    11: (-225.65, 0.00024425, -8.6422e-07, 8.4801e-09, -1.3355e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.479, 1.27, 1.58313),  # 1
    (4.156, 1.02, None),
    (6.918, 2.18, 1.883),
    (27.081, 2.38, None),
    (INF, 2.2, None),  # 5
    (INF, 0.52, None),
    (-5.756, 0.7, 1.84666),
    (191.732, 3.38, 1.7725),
    (-6.414, 0.13, None),
    (11.399, 2.55, 1.6691),  # 10
    (-93.263, 2.54, None),
    (INF, 2.81, 1.51633),
    (INF, 5.771612, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6865031B2/embodiment-3")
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
