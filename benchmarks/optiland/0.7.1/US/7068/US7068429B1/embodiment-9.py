"""Zoom lens, 11 elements, 6.35 to 17.94 mm, f/3.6 to 3.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d18, d21, d25
    1: (1.0, 10.0, 5.31, 2.63, 0.000966),
    2: (8.82, 2.18, 2.53, 5.41, -0.000379),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.4297955, -0.00023539724, 1.6903292e-06, 6.1118535e-07, -5.2310178e-09),
    16: (0.0011593, 0.00015094537, 6.8862656e-06, 2.6514713e-07, 1.0489364e-08),
    22: (0.0661117, -1.6216354e-05, -1.0893213e-05, -3.966934e-07, 9.9528493e-09),
    23: (-0.4461051, 0.00056572346, -2.4120213e-05, 3.5330598e-07, -1.9060788e-08),
}  # fmt: skip


def rows(d8, d13, d18, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (92.528, 0.85, 1.92286),  # 1
        (19.5718, 2.06, None),
        (INF, 11.0, 1.83481),
        (INF, 0.1, None),
        (INF, 2.5, 1.72916),  # 5
        (-30.0618, 0.1, None),
        (16.0448, 2.57, 1.72916),
        (9606.2976, d8, None),
        (-26.5556, 0.6, 1.6393),
        (6.0137, 1.4, None),  # 10
        (-18.0172, 0.61, 1.51742),
        (6.1246, 1.85, 1.84666),
        (26.0678, d13, None),
        (INF, 0.5, None),
        (6.3267, 1.88, 1.56865),  # 15
        (-28.5865, 0.3, None),
        (7.7735, 0.6, 1.84666),
        (5.5358, d18, None),
        (8.0155, 0.9, 1.92286),
        (5.0, 2.57, 1.48749),  # 20
        (206.8109, d21, None),
        (-1669.297, 1.24, 1.50842),
        (-48.5474, 4.96, None),
        (INF, 1.0, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7068429B1/embodiment-9")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
