"""US10564394B2/example-3: wide-angle lens, 6 elements, 1.89 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.89 / 2.25
HALF_FIELD = 60.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1984.021, 0.538, (1.5348, 55.66)),  # 1
    (1.962, 0.629, None),
    (INF, -0.043, None),  # 3: stop
    (1.754, 0.584, (1.5443, 55.86)),
    (-2.754, 0.096, None),  # 5
    (-177.042, 0.21, (1.6503, 21.54)),
    (6.45, 0.11, None),
    (-11.527, 0.645, (1.5348, 55.66)),
    (-0.666, 0.035, None),
    (-2.64, 0.31, (1.6391, 23.25)),  # 10
    (15.473, 0.149, None),
    (1.966, 0.398, (1.5348, 55.66)),
    (0.773, 0.29, None),
    (INF, 0.145, (1.5168, 64.2)),
    (INF, 0.525, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.43539e-01, -8.83772e-02, 4.82799e-02, -1.64677e-02, 2.28611e-03, 0.0, 0.0),
    2: (0.0, 3.90095e-01, -2.67894e-01, 6.80042e-01, -3.79474e-01, 0.0, 0.0, 0.0),
    4: (0.0, 4.33654e-03, -6.41647e-01, 1.97997e+00, -6.3576e+00, 0.0, 0.0, 0.0),
    5: (0.0, -6.46283e-01, 9.17502e-01, -2.45505e+00, 6.3585e-01, 0.0, 0.0, 0.0),
    6: (0.0, -8.26642e-01, 4.96005e-01, 1.25283e+00, -7.75115e+00, 1.0542e+01, 0.0, 0.0),
    7: (0.0, -3.86847e-01, 8.88156e-01, -1.51335e+00, 9.44637e-01, 1.967e-01, 0.0, 0.0),
    8: (0.0, -2.55928e-01, 1.76492e+00, -4.22142e+00, 5.51485e+00, -4.10168e+00, 1.20191e+00, 0.0),
    9: (-3.16023, -2.54785e-01, 6.34072e-01, -1.33848e-01, -2.34264e+00, 5.71799e+00, -5.45873e+00, 1.87436e+00),
    10: (0.0, 5.56199e-01, -6.12178e-01, 1.08046e-01, 1.71282e-01, -1.20888e-01, 2.84071e-02, -4.72685e-03),
    11: (0.0, 4.16255e-01, -5.72207e-01, 3.38187e-01, -8.46553e-02, -6.23633e-03, 8.00436e-03, -1.26107e-03),
    12: (0.0, -1.72099e-01, -5.6364e-03, -3.18739e-03, 4.51248e-02, -3.21187e-02, 8.8435e-03, -8.93978e-04),
    13: (-4.65433, -1.25077e-01, 6.58266e-02, -4.2103e-02, 1.62408e-02, -2.8827e-03, 8.1554e-05, 2.32413e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10564394B2/example-3")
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
