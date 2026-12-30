"""Camera lens with Fresnel face, 3.68 mm, f/2.8, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, -0.007697852, 0.001748059),
    3: (-0.3406813, -0.01720708, -0.006403819),
    4: (-0.3406813, -0.01720708, -0.006403819),
    5: (-2.688579, -0.0142359, 0.001669059),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.396, None),  # 1
    (4.024, 1.662, 1.62),
    (1.677, 0.02, 1.492),
    (1.677, 2.052, 1.543),
    (-2.391, 1.0, None),  # 5
    (INF, 1.0, 1.517),
    (INF, 0.8725638, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6717747B2/example-1")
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
