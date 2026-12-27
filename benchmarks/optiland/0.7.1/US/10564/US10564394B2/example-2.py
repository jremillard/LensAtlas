"""US10564394B2/example-2: wide-angle lens, 6 elements, 1.63 mm, f/2.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.63 / 2.39
HALF_FIELD = 60.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.809, 0.345, (1.5348, 55.66)),  # 1
    (1.202, 0.883, None),
    (INF, -0.009, None),  # 3: stop
    (1.827, 0.697, (1.5443, 55.86)),
    (-1.405, 0.198, None),  # 5
    (23.439, 0.21, (1.6503, 21.54)),
    (2.312, 0.12, None),
    (-159.598, 0.737, (1.5348, 55.66)),
    (-0.747, 0.035, None),
    (-2.987, 0.31, (1.6391, 23.25)),  # 10
    (82.236, 0.051, None),
    (1.977, 0.41, (1.5348, 55.66)),
    (0.862, 0.25, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.52, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 3.7111e-01, -3.49809e-01, 2.5418e-01, -1.06048e-01, 1.68999e-02, 0.0, 0.0),
    2: (0.531502, 4.86718e-01, 1.00383e+00, -5.01632e+00, 1.08784e+01, -8.0215e+00, 0.0, 0.0),
    4: (-3.36243, -4.24428e-02, -6.67505e-01, 2.84787e+00, -1.37578e+01, 0.0, 0.0, 0.0),
    5: (0.0, -4.06448e-01, -3.11136e-01, 1.11316e+00, -3.20483e+00, 0.0, 0.0, 0.0),
    6: (0.0, -8.91305e-01, -3.19409e-01, 2.99668e+00, -8.0566e+00, 7.22205e+00, 0.0, 0.0),
    7: (0.400696, -5.97792e-01, 5.61063e-01, -1.48239e-01, -4.60255e-01, 3.77686e-01, 0.0, 0.0),
    8: (0.0, -1.45604e-01, 7.35653e-01, -1.65845e+00, 2.04582e+00, -1.4425e+00, 3.8476e-01, 0.0),
    9: (-3.02592, -1.67774e-01, -3.02623e-02, 1.20562e+00, -2.984e+00, 3.57018e+00, -2.1625e+00, 5.29046e-01),
    10: (0.0, 3.05311e-01, -3.17984e-01, -8.51208e-02, 2.99387e-01, -2.60502e-01, 1.03329e-01, -1.50137e-02),
    11: (0.0, 4.19085e-01, -6.87332e-01, 5.47065e-01, -2.73205e-01, 8.64238e-02, -1.56533e-02, 1.21529e-03),
    12: (0.0, -1.74202e-01, -2.99644e-03, 1.37171e-03, 2.36033e-02, -1.47522e-02, 3.42094e-03, -2.95009e-04),
    13: (-6.45245, -1.28923e-01, 4.27165e-02, -1.64241e-02, 4.82842e-03, -3.35157e-04, -1.24427e-04, 1.68283e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10564394B2/example-2")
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
