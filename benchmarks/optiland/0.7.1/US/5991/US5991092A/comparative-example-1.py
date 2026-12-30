"""Zoom lens, 27 elements, 8.47 to 146.45 mm, f/1.54 to 1.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 33
EPD = 0.42  # no value depends on it

POSITIONS = {  # d16, d23, d32, d53
    1: (5.61, 174.99, 4.14, 16.4956),
    2: (120.0, 29.99, 34.75, 16.49621),
    3: (131.86, 5.14, 47.76, 16.48324),
}


def rows(d16, d23, d32, d53):
    """Surfaces 1 to 53: radius, thickness, index."""
    return [
        (557.674, 4.3, 1.7725),  # 1
        (112.434, 28.0, None),
        (-261.504, 3.8, 1.7725),
        (1511.372, 1.0, None),
        (220.911, 10.0, 1.84665),  # 5
        (1851.518, 3.5, None),
        (140.717, 20.0, 1.43875),
        (-533.163, 0.2, None),
        (327.636, 3.7, 1.80517),
        (123.96, 10.0, None),  # 10
        (256.585, 14.0, 1.497),
        (-390.798, 0.2, None),
        (199.332, 13.5, 1.497),
        (-1588.801, 0.2, None),
        (178.311, 10.5, 1.58913),  # 15
        (1463.638, d16, None),
        (312.156, 3.0, 1.741),
        (60.683, 9.0, None),
        (-124.275, 2.0, 1.80609),
        (87.224, 7.0, None),  # 20
        (-97.663, 2.0, 1.72916),
        (66.987, 8.3, 1.84665),
        (-198.16, d23, None),
        (380.255, 7.0, 1.497),
        (-115.029, 0.2, None),  # 25
        (521.702, 2.4, 1.84665),
        (90.397, 10.0, 1.497),
        (-174.832, 0.2, None),
        (103.262, 8.0, 1.497),
        (-183.397, 0.2, None),  # 30
        (96.388, 6.0, 1.497),
        (1604.787, d32, None),
        (INF, 6.5, None),
        (-82.393, 2.0, 1.7725),
        (19.137, 7.4, 1.84665),  # 35
        (115.915, 5.3, None),
        (-25.397, 2.0, 1.804),
        (-2425.007, 13.2, None),
        (-90.368, 6.5, 1.73399),
        (-31.581, 4.0, None),  # 40
        (-339.654, 5.0, 1.5168),
        (-81.885, 0.2, None),
        (40.65, 5.0, 1.51741),
        (76.364, 2.0, 1.8348),
        (34.508, 5.0, None),  # 45
        (65.11, 12.3, 1.5168),
        (-27.275, 2.0, 1.80517),
        (-104.073, 0.2, None),
        (82.795, 9.7, 1.5168),
        (-48.144, 0.0, None),  # 50
        (INF, 33.0, 1.58267),
        (INF, 13.2, 1.51633),
        (INF, d53, None),  # 53
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5991092A/comparative-example-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
