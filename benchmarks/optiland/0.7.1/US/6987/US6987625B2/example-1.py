"""Camera lens, 3 elements, 5.14 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.5097, 0.072970845, 0.007626011, 0.0, 0.0),
    2: (0.9109, 0.058065758, -0.015618288, 0.04722669, 0.0),
    3: (0.0, -0.022531811, 0.0, 0.0, 0.0),
    4: (-0.892, -0.013135149, 0.011132169, 0.0, 0.0),
    5: (0.0, -0.085129015, 0.012008824, 0.0, 0.0),
    6: (0.0, -0.073321707, 0.011080802, -0.0012612973, 4.6066465e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.633, 1.1, 1.525),  # 1
    (3.179, 0.66, None),
    (-4.2, 1.1, 1.525),
    (-1.537, 0.2, None),
    (-4.059, 0.7, 1.585),  # 5
    (5.947, 1.0, None),
    (INF, 0.5, 1.517),
    (INF, 0.6869862, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6987625B2/example-1")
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
