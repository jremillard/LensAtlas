"""Miniature camera lens, 7 elements, 1.17 mm, f/1.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.859162

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-25.8306, -0.001555, -4.7647e-07, -1.6844e-06, 1.0143e-06, -3.565e-08),
    2: (-0.873, 0.0021369, 0.0067554, 0.0041736, -0.0015156, 2.1724e-05),
    3: (0.3268, 0.0020313, -0.0095916, -0.0024081, -0.010379, 0.0),
    4: (1.818, 0.016921, -0.0004383, -0.022111, -0.0063648, 0.0),
    5: (20.038, -0.010556, -0.01158, -0.016975, -0.002823, 0.0),
    6: (-18.7054, 0.011054, -0.010891, -0.002222, -0.0061912, 0.0),
    8: (0.6978, -0.0055083, 0.003299, 0.0, 0.0, 0.0),
    9: (1.4705, -0.027053, 0.022625, 0.0092111, -0.002978, 0.0),
    10: (-50.4459, -0.12615, 0.033542, -0.018648, -0.011563, 0.0),
    11: (-7.5312, -0.053907, 0.058428, -0.024414, -0.00023524, 0.0),
    12: (-11.1573, 0.0021277, 0.013774, -0.0019614, -0.0033607, 0.0),
    13: (-3.692, -0.037354, -0.021428, 0.002385, 0.0021489, 0.0),
    14: (9.718, -0.060284, -0.061189, 0.01037, 0.0039951, 0.0),
    15: (0.0, -0.098888, 0.011824, -0.00068139, 0.00050016, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.0872, 0.25, 1.54),  # 1
    (0.8846, 2.1774, None),
    (1.9307, 0.3383, 1.55),
    (2.547, 0.4152, None),
    (-10.431, 0.239, 1.67),  # 5
    (-12.2179, 0.2969, None),
    (INF, -0.2387, None),
    (2.2588, 0.7502, 1.55),
    (-2.7203, 0.3944, None),
    (3.1672, 0.26, 1.67),  # 10
    (1.2493, 0.0483, None),
    (1.7227, 1.1251, 1.54),
    (-1.4035, 0.3134, None),
    (-6.3431, 0.25, 1.67),
    (3.3322, 0.8804, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11067777B2/table-23")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=75.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
