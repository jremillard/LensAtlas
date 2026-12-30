"""Infrared lens, 4 elements, 4.403 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.034283, 0.00011032, 0.0047704, -0.0029726, 0.0029195, 2.6712e-05),
    3: (-8.7586, 0.018469, -0.010791, -0.0086025, 0.02348, -0.022376),
    5: (-58.159, -0.025303, -0.063546, -0.018315, 0.06539, -0.042075),
    6: (-19.89, -0.029337, -0.017596, 0.0034571, 0.006271, 0.011995),
    7: (-36.186, -0.038366, 0.0051598, -0.012022, -0.00040816, 0.0019043),
    8: (-0.91698, 0.068827, -0.0241, 0.010584, -0.0020709, 9.4568e-05),
    9: (-5.5972, -0.015878, 0.008691, -0.00026359, -0.00020253, 1.7584e-05),
    10: (3.7657, -0.039438, 0.0094188, -0.0019771, 0.00022033, -1.0637e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (1.595, 0.89, 1.5364),
    (3.355, 0.121, None),
    (INF, 0.156, None),
    (5.024, 0.365, 1.6291),  # 5
    (5.206, 0.47, None),
    (-9.806, 1.467, 1.6162),
    (-1.6, 0.468, None),
    (-1.667, 0.445, 1.6291),
    (6.097, 0.544, None),  # 10
    (INF, 0.3, 1.51),
    (INF, 0.075, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10228542B2/embodiment-5")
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
