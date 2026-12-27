"""US12124109B2/embodiment-3: wide-angle lens, 8 elements, 2.542 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.542 / 1.85
HALF_FIELD = 50.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -3.093, None),  # 1: stop
    (117.245, 0.403, (1.5444, 55.82)),
    (2.905, 2.375, None),
    (1.84, 0.516, (1.5444, 55.82)),
    (23.809, 0.714, None),  # 5
    (-4.267, 0.27, (1.5444, 55.82)),
    (-4.342, 0.023, None),
    (-43.267, 0.27, (1.5444, 55.82)),
    (-54.495, 0.051, None),
    (4.551, 0.25, (1.661, 20.53)),  # 10
    (3.634, 0.085, None),
    (5.101, 0.547, (1.5444, 55.82)),
    (7.362, 0.381, None),
    (-492.053, 0.94, (1.5444, 55.82)),
    (-0.981, 0.05, None),  # 15
    (21.691, 0.732, (1.6449, 22.54)),
    (1.068, 0.649, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.32, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (200.0, 6.9466e-02, -3.1096e-02, 1.1395e-02, -3.2052e-03, 6.5616e-04, -9.3576e-05, 8.7157e-06, -4.738e-07, 1.1364e-08),
    3: (1.0958, 8.0288e-02, -2.2581e-02, -3.0011e-03, 1.0231e-02, -7.0767e-03, 2.761e-03, -6.5167e-04, 8.6441e-05, -5.2141e-06),
    4: (-0.72688, 1.8802e-02, 4.5325e-03, -1.397e-02, 8.2106e-02, -2.1766e-01, 3.2742e-01, -2.8819e-01, 1.3816e-01, -2.8098e-02),
    5: (-39.45, 2.953e-03, -3.1253e-02, 1.6028e-01, -4.7974e-01, 8.8825e-01, -1.0291e+00, 7.1972e-01, -2.7593e-01, 4.3885e-02),
    6: (15.704, 1.0659e-03, -3.3667e-01, 1.7304e+00, -5.9073e+00, 1.3475e+01, -1.9973e+01, 1.8465e+01, -9.696e+00, 2.2238e+00),
    7: (8.8917, 4.4731e-01, -3.6168e+00, 1.0986e+01, -2.2957e+01, 3.6045e+01, -4.1168e+01, 3.1455e+01, -1.414e+01, 2.8113e+00),
    8: (200.0, 4.5462e-01, -3.1069e+00, 8.3208e+00, -1.8376e+01, 3.3047e+01, -4.22e+01, 3.4189e+01, -1.5573e+01, 3.0338e+00),
    9: (-200.0, -8.921e-01, 4.344e+00, -1.5217e+01, 3.2825e+01, -4.5385e+01, 4.0471e+01, -2.2616e+01, 7.2427e+00, -1.0218e+00),
    10: (-17.336, -9.5017e-01, 3.6547e+00, -1.1193e+01, 2.3377e+01, -3.2591e+01, 2.9732e+01, -1.7159e+01, 5.7294e+00, -8.5339e-01),
    11: (4.4121, -2.1936e-01, 7.9868e-02, 1.5231e-01, -2.5655e-01, 1.0534e-01, 5.7055e-02, -7.0846e-02, 2.5421e-02, -3.2494e-03),
    12: (-35.92, 6.6312e-03, -6.2875e-01, 1.4853e+00, -1.9021e+00, 1.5433e+00, -8.0391e-01, 2.5953e-01, -4.7193e-02, 3.6962e-03),
    13: (-187.96, 3.8814e-02, -3.1453e-01, 4.1872e-01, -3.4913e-01, 1.9082e-01, -7.1467e-02, 1.9435e-02, -3.8035e-03, 3.9845e-04),
    14: (200.0, 8.6941e-02, -3.9146e-02, -7.7992e-02, 1.3009e-01, -9.8168e-02, 4.1798e-02, -1.0353e-02, 1.4214e-03, -8.5604e-05),
    15: (-4.7133, -1.1627e-03, 7.6255e-02, -1.3045e-01, 1.1389e-01, -5.9595e-02, 1.8478e-02, -3.2374e-03, 2.8965e-04, -1.0029e-05),
    16: (84.311, 3.6502e-02, -1.1163e-01, 7.518e-02, -2.9469e-02, 7.5674e-03, -1.2267e-03, 1.112e-04, -3.9801e-06, -4.309e-08),
    17: (-7.1705, -1.1961e-02, -1.7544e-02, 1.3599e-02, -5.7897e-03, 1.629e-03, -3.0211e-04, 3.5104e-05, -2.2985e-06, 6.4408e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12124109B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
