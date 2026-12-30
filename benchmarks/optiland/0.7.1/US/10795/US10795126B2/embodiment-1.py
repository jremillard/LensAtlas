"""Miniature camera lens, 6 elements, 4.142 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.20249, -0.015428041, -0.000178949, -0.013656701, 0.01435584, -0.009195672, 0.002907094, -0.001579928),
    2: (-0.52186, -0.036923944, -0.002364246, 0.000853028, -0.004370303, -0.01038992, 0.00571986, -0.003339029),
    3: (-5.9898, 0.03455953, -0.040884978, 0.000992382, 0.03631245, -0.065131128, 0.029770727, -0.006519331),
    4: (34.622, -0.042647448, -0.030153857, -0.030103765, 0.053949256, -0.061721515, 0.024287835, -0.00158156),
    5: (-87.497, -0.084310139, -0.041277888, -0.0540273, -0.005469578, 0.026435228, 0.003596693, -0.002194452),
    6: (-33.549, -0.055510892, 0.041927937, -0.14075264, 0.15079858, -0.087599637, 0.020718678, 0.000693048),
    7: (3.9999, -0.030829924, 0.0377289, 0.068611789, -0.056649766, -0.011476166, 0.021779831, -0.004409714),
    8: (-0.35152, 0.012966801, -0.035469947, 0.0544008, -0.037539066, 0.015999377, -0.002388634, 0.000337759),
    9: (-6.9365, 0.012000459, -0.18684903, 0.36548112, -0.43554324, 0.30329521, -0.11065139, 0.016045737),
    10: (-4.021, -0.15259646, 0.2441566, -0.25744355, 0.17092834, -0.063920236, 0.0123, -0.000961),
    11: (-7.303, -0.15259646, 0.030167585, -0.002065044, -0.000262194, 1.37e-05, 7.15e-06, -6.96e-07),
    12: (-5.5013, -0.11244939, 0.017101392, -0.002925497, 0.000305254, -1.7e-05, 4.24e-07, -1.09e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.836, 0.319, 1.546),  # 1
    (1.904, 0.092, None),
    (2.158, 0.541, 1.514),
    (8.334, 0.299, None),
    (8.817, 0.217, 1.5591),  # 5
    (8.741, 0.266, None),
    (-3.059, 0.511, 1.6902),
    (-1.65, 0.079, None),
    (-1.49, 0.401, 1.7097),
    (-3.692, 0.24, None),  # 10
    (1.343, 0.732, 1.7102),
    (1.302, 0.811, None),
    (INF, 0.21, 1.5168),
    (INF, 0.79, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10795126B2/embodiment-1")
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
