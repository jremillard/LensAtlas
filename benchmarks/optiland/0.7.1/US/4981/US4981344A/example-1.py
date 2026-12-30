"""Symmetric wide-angle copying lens, 140 mm F/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.1552e-08, -7.3194e-12, -7.4588e-15, 9.3016e-17, 0.0),
    2: (0.0, 6.1558e-19, 3.2911e-19, 4.6912e-20, 4.2997e-17, 1.6241e-19),
    16: (0.0, -6.1558e-19, -3.2911e-19, -4.6912e-20, -4.2997e-17, -1.6241e-19),
    17: (0.0, 3.1552e-08, 7.3194e-12, 7.4588e-15, -9.3016e-17, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-353.627, 2.26, 1.59551),  # 1
    (267.305, 1.307, None),
    (30.696, 7.3, 1.765),
    (57.411, 1.963, None),
    (39.567, 2.404, 1.683),  # 5
    (23.036, 2.767, None),
    (60.748, 3.426, 1.717),
    (128.142, 5.241, None),
    (INF, 5.241, None),
    (-128.142, 3.426, 1.717),  # 10
    (-60.748, 2.767, None),
    (-23.036, 2.404, 1.683),
    (-39.567, 1.963, None),
    (-57.411, 7.3, 1.765),
    (-30.696, 1.307, None),  # 15
    (-267.305, 2.26, 1.59551),
    (353.627, 255.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4981344A/example-1")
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
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
