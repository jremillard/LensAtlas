"""Camera lens, 7 elements, 28.25 mm, f/2.08. Optiland 0.7.1.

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
    1: (0.0, -2.374e-05, -1.313e-07, -1.4094e-10, -1.0233e-12),
    11: (1.075, -5.4842e-05, 3.2652e-07, -2.9558e-09, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.6431, 4.829, 1.7725),  # 1
    (16.3353, 4.709, None),
    (28.5559, 4.764, 1.7725),
    (-15.2447, 0.8, 1.59551),
    (32.758, 1.529, None),  # 5
    (INF, 0.716, None),
    (161.5334, 2.2, 1.58921),
    (13.5571, 5.835, 1.7725),
    (-11.6513, 2.2, 1.8061),
    (-25.0755, 7.945, None),  # 10
    (-15.7322, 1.65, 1.48749),
    (-288.3362, 9.788327, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805359A/example-8")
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
