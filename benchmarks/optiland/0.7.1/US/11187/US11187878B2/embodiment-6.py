"""Zoom lens, 23 elements, 25 to 300 mm, f/2.8 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4358  # um
STOP = 28
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d19, d22, d27
    1: (1.49, 62.38, 0.83, 5.28),
    2: (25.82, 25.13, 11.09, 7.94),
    3: (41.03, 8.31, 16.03, 4.6),
    4: (55.91, 0.88, 12.24, 0.95),
    5: (62.32, 0.81, 0.71, 6.14),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    12: (0.0, 3.63112e-08, -5.38613e-12, 2.23842e-16, 6.028e-20, 0.0, 0.0, 0.0),
    19: (0.291144, -5.70922e-06, 2.85087e-08, -1.13749e-09, 2.01106e-11, -1.87625e-13, 8.79558e-16, -1.63214e-18),
    23: (2.00155, -3.18694e-06, 1.677e-10, 9.5392e-12, -7.94125e-14, 3.34689e-16, -7.06581e-19, 5.85971e-22),
}  # fmt: skip


def rows(d12, d19, d22, d27):
    """Surfaces 1 to 41: radius, thickness, index."""
    return [
        (-197.46263, 3.5, 1.673),  # 1
        (168.79224, 2.86612, None),
        (252.80636, 9.93371, 1.43387),
        (-237.35006, 0.2, None),
        (246.56553, 9.22598, 1.43387),  # 5
        (-272.16206, 11.68863, None),
        (154.71924, 6.25632, 1.43387),
        (701.55585, -0.09379, None),
        (149.56789, 9.09653, 1.43387),
        (-486.12842, 0.46813, None),  # 10
        (92.97178, 7.00797, 1.59522),
        (296.2767, d12, None),
        (1907.44452, 1.3, 1.95375),
        (21.51475, 5.98948, None),
        (-42.14301, 1.1, 1.496999),  # 15
        (36.38998, 5.50233, 1.85478),
        (-33.0164, 1.08048, None),
        (-28.21283, 1.1, 1.882997),
        (-569.66975, d19, None),
        (-57.113, 1.3, 1.816),  # 20
        (499.65237, 2.2492, 1.95906),
        (-265.11503, d22, None),
        (77.28192, 6.38615, 1.729157),
        (-63.83181, 0.18, None),
        (134.47946, 1.1, 1.85478),  # 25
        (69.91155, 4.78607, 1.48749),
        (-283.50046, d27, None),
        (INF, 14.12157, None),
        (-480.27321, 4.22641, 1.496999),
        (-44.13583, 1.4, 1.95375),  # 30
        (-76.39909, 36.99103, None),
        (125.95467, 5.44342, 1.531717),
        (-54.39829, 1.15328, None),
        (49.00772, 7.06779, 1.518229),
        (-42.75283, 1.2, 2.00069),  # 35
        (36.73612, 1.88528, None),
        (35.81354, 4.45132, 1.48749),
        (227.22313, 8.02559, None),
        (-20501.53027, 1.2, 1.882997),
        (30.41464, 7.83534, 1.808095),  # 40
        (-87.39518, 40.0, None),  # 41
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11187878B2/embodiment-6")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
