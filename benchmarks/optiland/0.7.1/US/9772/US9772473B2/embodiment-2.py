"""US9772473B2/embodiment-2: miniature camera lens, 5 elements, 3.398 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.398 / 2.2
HALF_FIELD = 40.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.32399, 0.526, (1.5441, 56.12)),
    (355.53042, 0.048, None),
    (-6.55181, 0.209, (1.6397, 23.53)),
    (7.80198, 0.312, None),  # 5
    (14.8934, 0.215, (1.6397, 23.53)),
    (9.69845, 0.381, None),
    (-4.68363, 0.551, (1.5441, 56.12)),
    (-1.05516, 0.416, None),
    (-2.36387, 0.3, (1.5352, 56.12)),  # 10
    (1.77356, 0.38, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.376, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.7911e-02, 2.5431e-02, -1.2792e-01, -1.7725e-03, 6.3301e-02, 5.067e-02, -3.7296e-01),
    3: (0.0, -4.4912e-02, -5.6503e-02, 6.3064e-02, -1.9455e-01, -1.7115e-01, 3.6001e-02, 2.0336e-01),
    4: (0.0, 7.9233e-02, 8.9081e-02, -4.5298e-02, -9.0888e-02, -9.4864e-02, 1.4091e-02, 3.3084e-01),
    5: (70.744, 1.0782e-01, 3.1113e-02, 5.8667e-02, 1.1929e-01, -2.3499e-01, -2.5205e-01, 4.3843e-01),
    6: (117.71, -2.8027e-01, 2.5389e-02, -8.7283e-02, 3.4021e-04, 3.0528e-01, 3.8505e-01, -5.4463e-01),
    7: (93.813, -1.9537e-01, -5.4123e-02, 2.4909e-02, 5.9591e-02, 5.4918e-02, 4.7985e-02, -2.8041e-02),
    8: (12.084, 1.434e-02, -1.2626e-02, -3.8186e-02, 4.0802e-03, 2.9598e-03, 1.6856e-03, 2.7792e-03),
    9: (-3.6624, -6.4987e-02, 9.4751e-02, -4.2001e-02, 6.8207e-03, -8.7852e-04, 5.3131e-04, -2.0015e-04),
    10: (-3.9477, -4.3255e-02, 1.4072e-02, 7.3052e-04, -3.2464e-04, -2.0455e-05, -6.4815e-06, 2.1743e-06),
    11: (-15.889, -6.1925e-02, 1.8415e-02, -4.778e-03, 5.8024e-04, -4.1232e-05, -7.1163e-07, 6.3085e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9772473B2/embodiment-2")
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
