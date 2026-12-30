"""Television zoom lens, 32 elements, 6.77711 to 175.7309 mm, f/1.57 to 2.305. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 42
EPD = 0.34  # no value depends on it

POSITIONS = {  # d24, d32, d41, d62
    1: (3.88024, 165.6129, 2.63466, 13.87787),
    2: (93.09877, 2.64343, 76.3856, 13.85986),
}


def rows(d24, d32, d41, d62):
    """Surfaces 1 to 62: radius, thickness, index."""
    return [
        (488.767, 4.3, 1.76544),  # 1
        (110.546, 33.715, None),
        (-634.675, 4.1, 1.74015),
        (841.341, 12.008, None),
        (-316.814, 3.8, 1.73109),  # 5
        (1575.737, 1.0, None),
        (279.511, 13.944, 1.80518),
        (2639.822, 2.254, None),
        (612.711, 3.601, 1.80518),
        (236.057, 1.994, None),  # 10
        (238.876, 21.185, 1.43875),
        (-367.626, 0.12, None),
        (-1548.985, 9.116, 1.43875),
        (-303.229, 33.813, None),
        (340.221, 18.883, 1.43387),  # 15
        (-268.751, 0.12, None),
        (217.264, 3.8, 1.65558),
        (121.541, 0.905, None),
        (125.893, 25.2, 1.43387),
        (-728.956, 0.12, None),  # 20
        (191.492, 13.924, 1.497),
        (-10575.074, 0.12, None),
        (126.042, 8.619, 1.497),
        (206.431, d24, None),
        (101.557, 2.001, 1.741),  # 25
        (40.887, 8.612, None),
        (-73.765, 2.002, 1.713),
        (373.636, 3.751, None),
        (-74.246, 2.0, 1.713),
        (80.696, 9.463, 1.80518),  # 30
        (-50.43, 2.0, 1.804),
        (614.238, d32, None),
        (3116.791, 4.759, 1.43875),
        (-143.02, 0.12, None),
        (424.673, 5.395, 1.43875),  # 35
        (-165.266, 0.12, None),
        (202.403, 2.0, 1.84666),
        (84.183, 10.054, 1.497),
        (-167.05, 0.12, None),
        (97.43, 6.864, 1.497),  # 40
        (-531.773, d41, None),
        (INF, 7.008, None),
        (-61.798, 2.008, 1.72916),
        (33.228, 6.698, 1.80518),
        (-118.848, 1.788, None),  # 45
        (-45.186, 3.873, 1.80518),
        (-31.872, 4.768, 1.804),
        (224.705, 3.437, None),
        (-111.41, 13.869, 1.717),
        (-46.379, 8.216, None),  # 50
        (261.446, 5.44, 1.883),
        (85.857, 0.175, None),
        (54.652, 9.175, 1.48749),
        (-80.747, 0.359, None),
        (121.14, 5.435, 1.80809),  # 55
        (31.303, 8.27, 1.497),
        (-89.82, 0.12, None),
        (63.024, 8.686, 1.48749),
        (8584.213, 0.0, None),
        (INF, 33.0, 1.60859),  # 60
        (INF, 13.2, 1.51633),
        (INF, d62, None),  # 62
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7085069B2/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
