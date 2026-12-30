"""Projection television lens with liquid cooling, 90.77 mm F/1.01, lens 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-14.205306, -4.17615e-07, -7.58755e-10, 3.11083e-13, -3.26331e-17),
    2: (1.5, -1.25741e-06, 5.8753e-10, -1.83314e-13, 3.84552e-17),
    3: (8.0, 2.05903e-06, 7.77375e-10, -3.99801e-13, 7.17568e-17),
    4: (8.3999996, 1.58107e-06, 3.39912e-10, -1.74104e-13, 3.07068e-17),
    8: (0.0, -5.47788e-07, 3.08341e-10, -6.34311e-14, 9.31559e-18),
    9: (-15.3, -3.22064e-07, 2.42981e-09, -1.69278e-12, 2.46305e-16),
    10: (0.0, 1.58758e-06, 2.05251e-09, -9.15005e-13, 5e-17),
    11: (0.0, -1.62384e-06, 1.4618e-09, -6.25537e-13, 1.79061e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (106.18, 8.874, 1.49334),  # 1
    (267.06, 18.075, None),
    (-1483.8, 9.2, 1.49334),
    (-339.15, 9.1674, None),
    (76.594, 22.7, 1.59137),  # 5
    (-235.0, 1.08, None),
    (-270.0, 4.0, 1.5889),
    (-450.0, 10.8, None),
    (18535.0, 8.4, 1.49334),
    (-577.72, 30.0, None),  # 10
    (-55.5, 3.405, 1.49334),
    (-58.0, 11.49, 1.44704),
    (INF, 14.1, 1.56232),
    (-350.0, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5946142A/lens-3")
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
