"""Camera lens, 4 elements, 4.447 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-6.931905784, -0.022728129, 0.00754404, -0.120882615, 0.190255382, -0.170569182),
    2: (1.685468226, -0.062591768, 0.025905657, 0.007932732, -0.032116234, 0.001586222),
    3: (-109.5858235, -0.125032296, 0.117629109, -0.019028182, -0.010952473, 0.00199426),
    4: (-0.8464768, -0.011942677, -0.006390796, 0.024094875, -0.008536555, -0.000194419),
    5: (3.137785171, 0.135900298, -0.056422518, 0.009269688, 0.001783958, -0.00027557),
    6: (-1.620331273, 0.104272272, -0.037903127, 0.004095903, 0.000266103, 6.53813e-05),
    7: (-2.053674981, -0.050474781, 0.006059712, -0.000401431, 1.32845e-05, 6.5162e-07),
    8: (-4.089670435, -0.02517803, 0.002405567, -0.000181207, -3.49023e-06, 1.7108e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.249, 0.819, 1.53116),  # 1
    (-2.735, 0.151, None),
    (-6.667, 0.479, 1.58547),
    (3.408, 0.703, None),
    (-3.176, 0.727, 1.53116),  # 5
    (-1.4, 0.192, None),
    (2.102, 0.657, 1.53116),
    (1.131, 1.005, None),
    (INF, 0.21, 1.5168),
    (INF, 0.827, None),  # 10
    (INF, -0.002633, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7817356B2/embodiment-5")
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
