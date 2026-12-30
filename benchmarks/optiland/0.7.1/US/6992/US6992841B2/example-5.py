"""Camera lens, 2 elements, 3.8 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (0.1851335, -0.008102357, -0.007201421),
    2: (3.68725, -0.02216525, 0.130003),
    4: (0.0, -0.2408286, -1.297787),
    5: (0.7139493, 0.004035899, -0.02376845),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.928193, 0.9, 1.52692),  # 1
    (1.21047, 0.09, None),
    (INF, 0.21, None),
    (-1.36723, 1.1, 1.52692),
    (-1.36696, 0.0, None),  # 5
    (INF, 0.4, 1.51825),
    (INF, 1.801, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6992841B2/example-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
