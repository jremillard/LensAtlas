"""Miniature camera lens, 7 elements, 4.454 mm, f/2. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.21208, 0.002903279, -0.018604239, 0.002421564, 0.000132864, -0.000571392, -0.000678298, 0.000266764),
    2: (4.6492, 0.071642561, -0.43696173, 0.65846096, -0.4665856, 0.10770432, 0.047546368, -0.024307302),
    3: (-9.9759, 0.10379692, -0.60582534, 0.92525293, -0.663552, 0.1993728, 0.01327104, -0.018992333),
    4: (1.2664, 0.067763979, -0.4489472, 0.40673627, -0.1795072, 0.003319808, -0.003745382, 0.004908646),
    5: (4.6475, 0.11815415, -0.22139664, 0.13639385, -0.0630272, -0.00053801, 0.008137114, -0.001527972),
    6: (-89.593, -0.023800919, 0.012947346, 0.11726827, -0.1732608, 0.05609472, 0.042098688, -0.030005658),
    7: (27.253, -0.1473957, 0.021245793, 0.035371088, -0.01407488, -0.0283648, 0.012099584, 0.010040115),
    8: (1.5309, -0.090972877, 0.050723133, -0.026548325, 0.003920384, -0.001767014, -0.01482752, 0.022062694),
    9: (-1336.0, -0.031111568, -0.02665863, -0.004437675, -0.004442624, -0.00076841, 0.00072917, -0.00081068),
    10: (-14.103, -0.066540371, -0.007288124, 0.005552017, -0.002042368, 0.000412672, -1.55e-05, -3.38e-05),
    11: (-0.16084, -0.098248332, -0.003340385, 0.001250761, 0.000269722, -9.78e-06, 3.31e-06, -3.07e-06),
    12: (-0.12906, -0.041043543, -0.010226038, 0.004193675, -0.000874496, 6.99e-05, 1.11e-06, -4.29e-07),
    13: (-0.20672, -0.16831727, 0.043037336, -0.004285311, -1.04e-05, 1.1e-05, 2e-07, 9.54e-08),
    14: (-9.627, -0.072095874, 0.014802015, -0.002107767, 0.00015063, 2.36e-05, -5.53e-06, 2.89e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.809, 0.617, 1.5346),  # 1
    (5.058, 0.09, None),
    (2.664, 0.227, 1.6889),
    (1.825, 0.039, None),
    (2.679, 0.43, 1.5346),  # 5
    (6.612, 0.275, None),
    (-5.863, 0.397, 1.6355),
    (-3.104, 0.021, None),
    (-41.433, 0.119, 2.1883),
    (5.764, 0.197, None),  # 10
    (2.022, 0.73, 1.5346),
    (2.691215, 0.344, None),
    (3.01075, 0.915, 1.6355),
    (2.437512, 0.403, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.3974774, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10509204B2/embodiment-3")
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
