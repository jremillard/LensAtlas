"""Miniature camera lens, 5 elements, 6.9 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.4668, 0.0079218, 0.023146, -0.033436, 0.02365, -0.0092437),
    3: (-9.8525, 0.020102, 0.00020647, 0.0074394, -0.017529, 0.0045206),
    4: (10.7569, -0.0019248, 0.086003, 0.011676, -0.040607, 0.013545),
    5: (1.4395, 0.0051029, 0.24578, -0.17734, 0.29848, -0.1332),
    6: (0.0, 0.21629, 0.040134, 0.013615, 0.0025914, -0.012292),
    7: (-9.8953, 0.23297, 0.082917, -0.12725, 0.15691, -0.059624),
    8: (0.9938, -0.013522, -0.0070395, 0.014569, -0.015336, 0.0043707),
    9: (-6.8097, -0.10654, 0.012933, 0.00029548, -0.0018317, 0.00050111),
    10: (-7.3161, -0.18636, 0.083105, -0.018632, 0.0024012, -0.00012816),
    11: (0.0, -0.11927, 0.070245, -0.020735, 0.0026418, -0.00011576),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.466, None),  # 1
    (1.58, 0.894, 1.5345),
    (-11.2003, 0.02, None),
    (33.867, 0.246, 1.63549),
    (3.2281, 0.449, None),  # 5
    (-12.2843, 0.29, 1.5345),
    (7.7138, 2.02, None),
    (-2.3755, 0.597, 1.63549),
    (-1.8801, 0.068, None),
    (-1.81, 0.293, 1.5345),  # 10
    (-5.2768, 0.617, None),
    (INF, 0.41, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12066747B2/lens-system-1000")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
