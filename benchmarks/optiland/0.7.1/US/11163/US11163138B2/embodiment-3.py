"""Miniature camera lens, 6 elements, 3.489 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.58591

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.63023, -0.10796, 0.050079, -0.083537, -0.013649, 0.029669, 0.092694, -0.09537),
    3: (-2.5307, -0.11565, 0.20439, -0.16266, -0.34269, 0.26549, 0.63112, -0.59363),
    4: (0.93814, -0.20067, 0.20036, -0.23206, -0.14117, 0.13599, 0.1917, -0.16167),
    5: (-0.035, -0.14297, 0.012235, 0.0079564, 0.021205, -0.063443, -0.068251, 0.15399),
    6: (-4.8663, -0.20065, 0.004243, -0.081157, 0.12032, 0.031605, -0.13603, 0.08943),
    7: (0.24358, -0.084122, -0.10231, 0.0044017, 0.072199, -0.016464, -0.060169, 0.050925),
    8: (0.0, -0.14701, 0.016323, -0.043327, -0.017764, 0.050235, 0.071336, -0.051226),
    9: (2.9567, -0.096393, 0.025934, 0.012612, -0.011264, 0.018071, 0.010563, 0.0023332),
    10: (-4.666, -0.053315, -0.017623, -0.015046, 0.011314, -0.00033457, -0.0047026, -0.00094773),
    11: (-4.9069, 0.012261, -0.014954, 0.0016874, 0.0015334, 0.00042435, 0.00041623, -0.00014636),
    12: (-0.12791, -0.10593, 0.017405, 0.00016657, -0.003042, -3.8464e-06, -1.0149e-05, 1.4935e-06),
    13: (-6.1942, -0.04643, 0.0095723, -0.001679, 0.00012365, -2.0057e-06, -4.7513e-07, 2.1765e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.12, None),  # 1
    (1.682, 0.215, 1.6713),
    (1.28, 0.051, None),
    (1.467, 0.501, 1.5445),
    (8.605, 0.149, None),  # 5
    (2.358, 0.277, 1.497),
    (3.201, 0.338, None),
    (-3.593, 0.345, 1.883),
    (-2.385, 0.378, None),
    (-0.761, 0.25, 1.6613),  # 10
    (-1.133, 0.035, None),
    (1.472, 0.997, 1.5352),
    (1.45, 0.793, None),
    (INF, 0.21, 1.5168),
    (INF, 0.1, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11163138B2/embodiment-3")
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
lens = build(ROWS, angle=40.185)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
