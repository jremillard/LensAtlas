"""Zoom lens, 13 elements, 4.79 to 101.73 mm, f/1.67 to 3.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d14, d19, d25
    1: (0.65, 24.91, 7.41, 10.42),
    2: (24.06, 1.49, 14.7, 3.13),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    13: (0.2658882, -0.0055546402, 0.018502234, -0.083806206, 0.22883937, -0.40828551, 0.50957717, -0.463994, 0.31667363, -0.1648069, 0.066048569, -0.020454941, 0.0048821794, -0.00088938937, 0.00012134201, -1.1997289e-05, 8.1144363e-07, -3.3572686e-08, 6.40642e-10),
    14: (0.1819002, -0.0038851571, 0.00048333654, 2.5146645e-05, -7.7664992e-06, -2.0432233e-06, -3.4832048e-07, -2.5233303e-08, 2.4372757e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    16: (-0.127452, 0.00014683069, -1.3159263e-05, 3.1079403e-06, -1.0540577e-06, -2.3350201e-07, -4.0873342e-08, 1.2922684e-08, -2.1578031e-09, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    17: (0.008673, 0.00021109409, 7.479541e-05, -4.0702239e-06, -3.3824079e-06, 4.2237061e-07, -9.4170905e-08, -2.1497709e-08, 2.5458077e-09, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d14, d19, d25):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (49.0811, 1.3, 1.94595),  # 1
        (32.6747, 5.56, 1.43875),
        (157.8222, 0.1, None),
        (42.8997, 4.0, 1.497),
        (313.5051, 0.1, None),  # 5
        (27.6702, 3.35, 1.7859),
        (65.7808, d7, None),
        (46.2078, 0.6, 1.883),
        (5.7344, 3.1, None),
        (-63.4785, 0.61, 1.90366),  # 10
        (7.5057, 3.05, 1.92286),
        (INF, 0.1, None),
        (35.0, 1.1, 1.53389),
        (43.7705, d14, None),
        (INF, 1.4, None),  # 15
        (9.745, 3.0, 1.80348),
        (23.6658, 0.94, None),
        (9.1103, 0.6, 1.94595),
        (6.8045, d19, None),
        (19.6784, 2.4, 1.48749),  # 20
        (-18.0432, 0.68, None),
        (-9.6248, 0.55, 1.92286),
        (-13.8922, 0.1, None),
        (237.2688, 1.8, 1.62299),
        (-15.0336, d25, None),  # 25
        (INF, 1.7, 1.5168),
        (INF, 2.19, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9069155B2/example-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
