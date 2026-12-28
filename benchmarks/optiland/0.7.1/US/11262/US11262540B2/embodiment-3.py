"""US11262540B2/embodiment-3: miniature camera lens, 8 elements, 5.44 mm, f/1.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.44 / 1.55
HALF_FIELD = 23.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.933, 1.0, (1.545, 56.1)),  # 1
    (4.882, 0.034, None),
    (4.368, 0.525, (1.545, 56.1)),
    (-24.642, 0.037, None),
    (INF, 0.046, None),  # 5: stop
    (5.938, 0.16, (1.669, 19.5)),
    (2.589, 0.241, None),
    (5.106, 0.278, (1.639, 23.5)),
    (2.828, 0.477, None),
    (5.698, 0.168, (1.65, 21.5)),  # 10
    (8.205, 0.181, None),
    (21.021, 0.351, (1.672, 18.8)),
    (INF, 0.6, None),
    (1.557, 0.259, (1.544, 55.9)),
    (1.279, 0.453, None),  # 15
    (-3.923, 0.327, (1.688, 18.7)),
    (-22.218, 0.2, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.096, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-0.28473, 1.882e-03, 1.0394e-03, -5.6986e-04, 2.8654e-04, -6.1949e-05, 0.0, 0.0, 0.0),
    2: (-0.20699, -1.9981e-03, 4.2295e-03, -2.5212e-03, 4.5154e-04, 0.0, 0.0, 0.0, 0.0),
    3: (0.071295, -2.4268e-03, 6.4874e-03, -3.2498e-03, 3.6115e-04, 0.0, 0.0, 0.0, 0.0),
    4: (82.073, 1.218e-02, -9.3393e-04, -1.7021e-03, 6.7222e-04, -1.779e-04, 2.3254e-05, 0.0, 0.0),
    6: (-13.421, -4.1338e-02, 6.6041e-03, 3.3731e-02, -2.5193e-02, 7.9099e-03, -9.8203e-04, 0.0, 0.0),
    7: (-7.0746, 1.648e-03, 1.4507e-03, 3.516e-02, -3.0206e-04, -5.4998e-03, 2.839e-03, 0.0, 0.0),
    8: (-4.9629, -1.5027e-02, -1.7762e-03, 3.5862e-02, -2.3655e-02, 1.2553e-02, -3.0673e-03, 0.0, 0.0),
    9: (1.7708, -6.6964e-02, 3.1895e-02, -4.3379e-02, 4.1881e-02, -2.751e-02, 4.95e-03, -2.4421e-04, 0.0),
    10: (-19.48, -4.2935e-02, -2.9514e-01, 6.1495e-01, -9.7046e-01, 9.45e-01, -5.0473e-01, 1.0934e-01, 0.0),
    11: (-84.012, -7.094e-02, 1.3155e-02, -1.2811e-01, 2.8721e-01, -2.6435e-01, 1.1535e-01, -1.9269e-02, 0.0),
    12: (-50.0, -9.5163e-02, 1.6925e-01, -9.8991e-02, 2.9907e-02, -4.1308e-03, 9.8804e-05, 0.0, 0.0),
    13: (36.991, -1.2368e-01, 1.8191e-01, -1.4316e-01, 7.4071e-02, -2.195e-02, 3.3473e-03, -2.1886e-04, 0.0),
    14: (-6.29, -1.5798e-01, -5.8481e-02, 8.0356e-02, -2.1259e-02, -4.2909e-03, 2.9734e-03, -3.844e-04, 0.0),
    15: (-1.8764, -2.6035e-01, 1.2129e-01, -2.6659e-02, -3.5085e-03, 3.5173e-03, -8.9257e-04, 9.6523e-05, -2.4892e-06),
    16: (-37.911, -3.707e-01, 6.2273e-01, -4.9667e-01, 2.2892e-01, -6.412e-02, 1.0694e-02, -9.6727e-04, 3.6172e-05),
    17: (90.0, -4.8686e-01, 6.4468e-01, -4.31e-01, 1.6724e-01, -3.8509e-02, 5.0442e-03, -3.2801e-04, 7.0598e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11262540B2/embodiment-3")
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
