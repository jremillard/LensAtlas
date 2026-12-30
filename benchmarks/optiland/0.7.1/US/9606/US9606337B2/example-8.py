"""Zoom lens, 30 elements, 9.3 to 716.14 mm, f/1.76 to 3.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 31
EPD = 0.47  # no value depends on it

POSITIONS = {  # d10, d20, d22, d30
    1: (4.1494, 296.5791, 1.543, 2.3959),
    2: (191.9872, 26.5197, 6.4538, 79.7067),
    3: (196.6227, 3.9711, 1.2477, 102.826),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    11: (0.0, 2.7541588e-22, 2.220027e-07, 3.665596e-09, 3.5909489e-11, -1.9924682e-11, 7.9185956e-13, -5.7638394e-15, -1.511549e-16),
    22: (0.0, -8.9652271e-22, 1.5442509e-07, -5.7414857e-09, 1.4641121e-10, 1.9156089e-12, -9.808561e-14, 5.8482396e-16, 5.8511099e-18),
    26: (0.0, 6.6507804e-22, -2.6398668e-07, -1.0060099e-08, 3.5807861e-10, -2.288308e-12, -1.3269105e-13, 2.977825e-15, -1.8171297e-17),
}  # fmt: skip


def rows(d10, d20, d22, d30):
    """Surfaces 1 to 59: radius, thickness, index."""
    return [
        (1404.7647, 4.4, 1.834),  # 1
        (331.7428, 2.029, None),
        (330.6824, 25.1725, 1.43387),
        (-684.6165, 32.8963, None),
        (332.8725, 15.4555, 1.43387),  # 5
        (3192.0621, 0.12, None),
        (330.057, 18.0043, 1.43387),
        (-4225.7159, 2.9113, None),
        (173.7787, 13.4351, 1.43875),
        (294.8116, d10, None),  # 10
        (3646.4256, 2.8, 1.91082),
        (54.3093, 7.3207, None),
        (-83.4371, 1.6, 2.001),
        (337.9217, 4.5408, None),
        (-62.1882, 1.6, 1.95375),  # 15
        (128.3598, 6.5865, 1.89286),
        (-75.9599, 0.12, None),
        (629.8856, 9.4791, 1.79504),
        (-42.523, 1.62, 1.7725),
        (2233.523, d20, None),  # 20
        (185.158, 9.3099, 1.497),
        (-216.726, d22, None),
        (135.0164, 14.0074, 1.43875),
        (-170.1053, 2.0, 1.5927),
        (-547.0734, 0.25, None),  # 25
        (212.2662, 8.7456, 1.43875),
        (-201.9044, 0.12, None),
        (255.6587, 2.0, 1.8),
        (100.2233, 14.6056, 1.43875),
        (-192.7222, d30, None),  # 30
        (INF, 4.453, None),
        (-327.4803, 1.5, 1.72916),
        (69.9336, 0.12, None),
        (45.9379, 5.2438, 1.84661),
        (80.2736, 3.254, None),  # 35
        (-136.5718, 1.5, 1.48749),
        (172.9017, 9.693, None),
        (-48.1573, 1.5996, 1.95375),
        (64.0378, 7.958, 1.84661),
        (-45.9067, 0.2385, None),  # 40
        (-49.7226, 1.8719, 1.801),
        (50.1721, 8.9651, 1.804),
        (-90.0272, 0.1198, None),
        (379.5125, 11.4833, 1.51742),
        (-145.3944, 6.4985, None),  # 45
        (185.6172, 4.7307, 1.54814),
        (-90.8051, 5.4933, None),
        (144.8094, 1.4061, 1.95375),
        (44.8523, 2.4761, None),
        (45.775, 6.4411, 1.51633),  # 50
        (-73.1882, 0.1199, None),
        (61.333, 5.469, 1.48749),
        (-58.5284, 1.3999, 1.95375),
        (-429.0874, 0.25, None),
        (INF, 1.0, 1.51633),  # 55
        (INF, 0.0, None),
        (INF, 33.0, 1.60863),
        (INF, 13.2, 1.51633),
        (INF, 13.9324, None),  # 59
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9606337B2/example-8")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
