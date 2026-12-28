"""US10330892B2/example-1: camera lens, 8 elements, 11.68 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 11.68 / 1.4
HALF_FIELD = 33.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.753, 1.9, (1.5443, 55.86)),  # 1
    (-44.764, 0.097, None),
    (INF, 0.03, None),  # 3: stop
    (6.39, 0.697, (1.6503, 21.54)),
    (4.407, 1.119, None),  # 5
    (14.111, 1.343, (1.5348, 55.66)),
    (66.576, 1.559, None),
    (73.582, 1.714, (1.5348, 55.66)),
    (67.528, 0.645, None),
    (-21.307, 1.393, (1.5443, 55.86)),  # 10
    (-5.897, 0.022, None),
    (12.113, 1.873, (1.6503, 21.54)),
    (8.925, 0.935, None),
    (10.383, 0.725, (1.6503, 21.54)),
    (5.263, 0.381, None),  # 15
    (5.002, 0.918, (1.5348, 55.66)),
    (4.227, 0.66, None),
    (INF, 0.8, (1.5168, 64.2)),
    (INF, 0.503, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 5.072e-04, -4.305e-05, 2.86e-06, -6.362e-08, 0.0, 0.0, 0.0),
    2: (0.0, 3.442e-04, 1.779e-05, -1.518e-06, 2.437e-08, 0.0, 0.0, 0.0),
    4: (0.0, -6.434e-03, 4.044e-04, -2.178e-05, 4.977e-07, 0.0, 0.0, 0.0),
    5: (0.0, -8.339e-03, 4.662e-04, -2.978e-05, 8.28e-07, -1.185e-08, 0.0, 0.0),
    6: (0.0, -1.196e-03, -3.742e-05, 3.49e-06, -4.032e-07, 0.0, 0.0, 0.0),
    7: (0.0, -2.194e-03, -7.404e-07, -6.546e-07, -1.138e-07, 0.0, 0.0, 0.0),
    8: (0.0, -2.873e-03, -1.631e-05, 2.138e-06, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -2.525e-03, -1.271e-05, -2.625e-07, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -3.847e-04, 8.615e-05, -8.016e-06, 1.611e-07, 0.0, 0.0, 0.0),
    11: (-0.4857, 9.51e-05, 1.348e-04, -8.071e-06, 1.792e-07, 0.0, 0.0, 0.0),
    12: (0.0, -1.359e-03, 2.994e-05, -1.198e-05, 8.77e-07, -2.91e-08, 3.573e-10, 0.0),
    13: (0.0, -3.401e-04, -1.744e-04, 1.033e-05, -3.467e-07, 7.165e-09, -8.677e-11, 4.75e-13),
    14: (0.0, -4.966e-03, 6.239e-05, 4.058e-06, -1.593e-07, 2.27e-09, -1.419e-11, 2.797e-14),
    15: (-6.68, -3.832e-03, 1.186e-04, -2.411e-06, 4.486e-08, -4.991e-10, 1.81e-12, 0.0),
    16: (-12.15, -4.134e-03, 1.323e-04, -2.545e-06, 4.418e-08, -4.917e-10, 2.044e-12, 0.0),
    17: (-7.779, -2.513e-03, 9.012e-05, -2.544e-06, 4.82e-08, -4.812e-10, 1.817e-12, 0.0),
}  # fmt: skip

ELEMENTS = {4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10330892B2/example-1")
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
