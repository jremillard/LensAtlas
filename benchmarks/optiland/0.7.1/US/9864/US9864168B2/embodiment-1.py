"""Near-infrared lens, 3 elements, 2.5616 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -0.067839721, 0.044054737, -0.762442363, 1.398532503, -9.682710644, 35.71081656, -55.82129617),
    3: (0.0, -0.180210174, -0.755286781, 1.110817088, -1.677479594, -1.557681967, 0.0, 0.0),
    4: (0.0, -0.170304259, -1.774214489, 10.65840905, -23.70906044, 26.70690794, -16.200458, 0.0),
    5: (1.097413, -0.123411613, 1.169170197, -2.025499469, 5.905125575, -6.30895851, 3.199135509, 0.0),
    6: (-0.65339, -1.112804329, 1.164130931, -0.789364157, 0.259769069, 0.006464826, -0.016099134, 0.0),
    7: (-3.58075, -0.534342342, 0.635678424, -0.53439723, 0.275980253, -0.080064437, 0.009235139, 0.000289327),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.12727, None),  # 1
    (1.151139, 0.51, 1.5262),
    (-167.34, 0.296489, None),
    (-1.11041, 0.532417, 1.5262),
    (-1.21872, 0.510314, None),  # 5
    (1.230499, 0.361281, 1.5262),
    (0.764089, 0.36, None),
    (INF, 0.21, 1.5115),
    (INF, 0.385, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9864168B2/embodiment-1")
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
