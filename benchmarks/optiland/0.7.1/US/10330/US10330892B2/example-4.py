"""US10330892B2/example-4: miniature camera lens, 8 elements, 9.62 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 9.62 / 1.4
HALF_FIELD = 35.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.654, 1.44, (1.5443, 55.86)),  # 1
    (-52.527, 0.007, None),
    (INF, 0.03, None),  # 3: stop
    (28.912, 0.842, (1.5348, 55.66)),
    (-118.994, 0.025, None),  # 5
    (5.861, 0.582, (1.6503, 21.54)),
    (3.611, 1.18, None),
    (-56.607, 1.153, (1.5348, 55.66)),
    (-20.09, 0.03, None),
    (29.194, 1.42, (1.5348, 55.66)),  # 10
    (20.931, 0.717, None),
    (-71.271, 1.06, (1.5443, 55.86)),
    (-4.273, 0.03, None),
    (39.334, 1.314, (1.6142, 25.58)),
    (12.785, 1.091, None),  # 15
    (-596.915, 0.976, (1.5348, 55.66)),
    (4.724, 0.6, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.707, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -3.044e-04, -1.134e-04, 7.029e-06, -5.055e-07, 0.0, 0.0, 0.0),
    2: (0.0, 3.227e-05, 5.863e-05, -4.682e-06, -1.102e-07, 0.0, 0.0, 0.0),
    4: (0.0, 9.688e-04, 8.367e-06, 6.253e-06, -3.811e-07, 0.0, 0.0, 0.0),
    5: (0.0, 1.467e-04, -5.099e-06, -7.302e-06, 2.23e-07, 0.0, 0.0, 0.0),
    6: (0.0, -1.06e-02, 1.133e-03, -9.659e-05, 3.085e-06, 0.0, 0.0, 0.0),
    7: (0.0, -1.329e-02, 1.165e-03, -1.134e-04, 4.749e-06, -1.938e-07, 0.0, 0.0),
    8: (0.0, 7.142e-04, -4.235e-04, 2.352e-05, -1.274e-06, 0.0, 0.0, 0.0),
    9: (0.0, -1.174e-03, -2.137e-04, -7.893e-06, 1.974e-06, 0.0, 0.0, 0.0),
    10: (0.0, -5.103e-03, 4.127e-06, 1.013e-05, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, -5.227e-03, -1.359e-04, 2.546e-06, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -2.272e-03, 2.129e-04, -3.919e-05, 1.324e-06, 0.0, 0.0, 0.0),
    13: (-2.212, 1.136e-03, 1.929e-04, -2.471e-05, 8.844e-07, 0.0, 0.0, 0.0),
    14: (0.0, 2.994e-04, -6.053e-05, -4.085e-05, 5.056e-06, -2.651e-07, 5.185e-09, 0.0),
    15: (0.0, 3.755e-04, -4.308e-04, 3.645e-05, -1.847e-06, 5.787e-08, -1.028e-09, 7.869e-12),
    16: (0.0, -6.789e-03, 1.284e-04, 1.574e-05, -8.775e-07, 1.751e-08, -1.262e-10, 0.0),
    17: (-6.517, -5.093e-03, 2.558e-04, -9.904e-06, 2.414e-07, -3.223e-09, 1.835e-11, 0.0),
}  # fmt: skip

ELEMENTS = {4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10330892B2/example-4")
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
