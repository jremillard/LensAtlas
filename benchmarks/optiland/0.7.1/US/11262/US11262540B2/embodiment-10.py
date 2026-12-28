"""US11262540B2/embodiment-10: miniature camera lens, 8 elements, 5.67 mm, f/1.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.67 / 1.56
HALF_FIELD = 20.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.037, 1.19, (1.545, 56)),  # 1
    (-9.729, -0.063, None),
    (INF, 0.093, None),  # 3: stop
    (-9.427, 0.185, (1.66, 20.4)),
    (-73.72, 0.166, None),  # 5
    (-31.25, 0.16, (1.582, 30.2)),
    (3.087, 0.488, None),
    (INF, -0.42, None),
    (2.163, 0.601, (1.53, 55.8)),
    (2.885, 0.707, None),  # 10
    (6.102, 0.18, (1.584, 28.2)),
    (-5.983, 0.035, None),
    (-19.306, 0.233, (1.614, 26)),
    (4.392, 0.718, None),
    (-22.065, 0.409, (1.534, 55.9)),  # 15
    (2.886, 0.065, None),
    (12.419, 0.387, (1.65, 21.5)),
    (-22.684, 0.3, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.259, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.60388, 5.1124e-03, 1.0492e-03, -1.3832e-03, 9.3876e-04, -5.27e-04, 8.7629e-05, 0.0),
    2: (25.859, -3.9301e-03, 3.9686e-02, -3.7029e-02, 1.6678e-02, -3.7331e-03, 3.4792e-04, 0.0),
    4: (-88.327, -5.3078e-02, 1.2654e-01, -8.7424e-02, 3.5731e-02, -8.2279e-03, 7.8552e-04, 0.0),
    5: (90.0, -8.997e-02, 1.9925e-01, -1.5907e-01, 8.7062e-02, -2.8741e-02, 4.0276e-03, 0.0),
    6: (-90.0, 3.6956e-02, -6.7688e-02, 6.379e-02, -2.6192e-02, 5.0722e-03, -3.0301e-04, 0.0),
    7: (-3.8863, 2.1089e-01, -2.7893e-01, 2.148e-01, -8.4078e-02, 2.1428e-02, -3.7881e-03, 0.0),
    9: (0.4097, 3.7133e-02, -4.5057e-02, 2.0861e-02, 6.4853e-03, -4.3362e-03, 0.0, 0.0),
    10: (-2.6123, -7.8789e-02, 5.7975e-02, -2.8864e-02, -3.9088e-03, 3.2084e-03, 0.0, 0.0),
    11: (-45.273, -7.5384e-02, -1.8642e-01, 1.0991e-01, -1.7384e-01, 1.8136e-01, -5.3764e-02, 0.0),
    12: (12.338, 1.817e-01, -5.786e-01, 6.8105e-01, -5.6524e-01, 3.2872e-01, -7.7438e-02, 0.0),
    13: (50.336, 7.1945e-02, -3.5314e-01, 5.3027e-01, -4.636e-01, 2.1671e-01, -3.9534e-02, 0.0),
    14: (-82.8, -7.2376e-02, -5.7692e-02, 8.613e-02, -8.7622e-02, 4.5144e-02, -8.2883e-03, 0.0),
    15: (-90.0, -2.5367e-01, 6.8531e-02, 3.9419e-02, -6.8865e-02, 3.7204e-02, -8.573e-03, 6.815e-04),
    16: (0.31752, -2.3758e-01, 1.1153e-01, -3.5665e-02, -2.8165e-05, 4.1722e-03, -1.2749e-03, 1.2104e-04),
    17: (34.255, -5.0038e-02, 5.7099e-02, -4.0208e-02, 1.3143e-02, -1.7348e-03, 3.0961e-05, 6.9776e-06),
    18: (-82.36, -6.0346e-02, 7.267e-02, -4.7358e-02, 1.6165e-02, -3.1102e-03, 3.8782e-04, -2.6349e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11262540B2/embodiment-10")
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
