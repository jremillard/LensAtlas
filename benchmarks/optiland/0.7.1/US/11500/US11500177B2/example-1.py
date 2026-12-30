"""Miniature camera lens, 5 elements, 7.48 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.1944167, -0.02523871, 0.09199157, -0.1789006, 0.212089, -0.1587167, 0.07473722, -0.02125279, 0.00324386, -0.0001936626),
    3: (0.004529002, -0.05277475, 0.4436954, -1.274724, 2.060547, -2.076866, 1.32633, -0.5214595, 0.115156, -0.01092755),
    4: (-0.006569297, -0.1064933, 1.407599, -5.401015, 11.57504, -15.53488, 13.23544, -6.942236, 2.045456, -0.2592475),
    5: (-2.823199, -0.1098995, 2.048521, -9.669713, 26.17796, -44.63936, 48.24392, -32.0552, 11.95793, -1.918933),
    6: (0.002702205, 0.3922681, -1.398952, 6.926278, -24.56472, 55.76366, -81.04858, 72.63063, -36.44101, 7.817389),
    7: (-9.998433, 0.3162086, -0.501586, 1.677102, -4.528724, 7.634927, -8.620062, 6.694424, -3.269121, 0.75),
    8: (1.472126, 0.01891167, -0.1542715, 0.2808821, -0.2476616, 0.06001417, 0.07067003, -0.06698237, 0.02238755, -0.002691705),
    9: (0.5182821, 0.1302683, -0.3018548, 0.3028868, -0.2016911, 0.1080638, -0.04864797, 0.01543381, -0.002790345, 0.000210676),
    10: (7.902178, 0.07610052, -0.06163424, -0.1199121, 0.2431349, -0.1907962, 0.08106635, -0.01950349, 0.002496947, -0.0001322652),
    11: (3.599682, -0.02007221, 0.06065972, -0.09707002, 0.08017951, -0.03824375, 0.01062054, -0.001573679, 9.541943e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.715, None),  # 1
    (1.804, 1.0854, 1.544),
    (-37.1767, 0.2102, None),
    (11.293, 0.25, 1.671),
    (3.7779, 0.551, None),  # 5
    (-4.1268, 0.2501, 1.614),
    (93.0084, 1.9982, None),
    (-3.8734, 0.35, 1.535),
    (11.26, 0.0629, None),
    (165.6903, 0.8002, 1.671),  # 10
    (-4.817, 0.63, None),
    (INF, 0.11, 1.517),
    (INF, 0.1015, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11500177B2/example-1")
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
