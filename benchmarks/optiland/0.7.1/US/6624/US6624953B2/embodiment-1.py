"""Document scanner lens, 3 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 621.7  # of the object

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, -3.450525e-06, 2.542504e-09),
    4: (0.0, 5.38092e-06, 2.179542e-08),
    6: (0.0, -2.407739e-05, -6.683282e-08),
    7: (0.0, -1.372718e-05, -5.893919e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (26.21, 13.98, 1.7031),  # 1
    (136.51, 0.0, None),
    (91.95, 3.76, 1.5961),
    (18.64, 9.55, None),
    (INF, 2.43, None),  # 5
    (-42.7, 9.11, 1.4923),
    (-26.34, 85.9643, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6624953B2/embodiment-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))
