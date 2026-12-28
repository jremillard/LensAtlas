"""US11137578B2/embodiment-2: miniature camera lens, 7 elements, 4.827 mm, f/1.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.827 / 1.55
HALF_FIELD = 39.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.591, None),  # 1: stop
    (2.408, 0.62, (1.5462, 55.82)),
    (4.668, 0.072, None),
    (2.641, 0.419, (1.5462, 55.82)),
    (3.522, 0.405, None),  # 5
    (15.645, 0.241, (1.6667, 20.53)),
    (5.275, 0.078, None),
    (21.449, 1.249, (1.8088, 40.89)),
    (-14.218, 0.417, None),
    (9.891, 0.37, (1.6407, 23.82)),  # 10
    (3.901, 0.012, None),
    (2.111, 0.453, (1.5462, 55.82)),
    (5.255, 0.288, None),
    (3.02, 0.623, (1.5363, 55.69)),
    (1.659, 0.535, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.402, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.781, -4.73e-03, -4.32e-03, 2.24e-04, 1.28e-03, -8.93e-04, 1.86e-04, 8.64e-06),
    3: (-16.8, -3.2e-02, 3.83e-02, -1.75e-02, 5.7e-03, -1.48e-03, 5.06e-04, -3.51e-05),
    4: (2.2, -9.04e-02, 6.37e-02, -3.9e-02, 1.27e-02, -3.26e-03, 1.42e-03, -3.52e-04),
    5: (5.98, -4.4e-02, -1.3e-02, 5.1e-02, -9.85e-02, 7.99e-02, -2.93e-02, 3.74e-03),
    6: (143.0, -8.18e-02, 6.82e-02, -1.54e-01, 1.81e-01, -1.14e-01, 3.87e-02, -5.83e-03),
    7: (-59.1, -4.36e-02, 1.13e-01, -1.88e-01, 1.87e-01, -9.96e-02, 3.07e-02, -4.64e-03),
    8: (220.0, -4.82e-02, 9.93e-02, -1.13e-01, 6.85e-02, -1.75e-02, 2.65e-03, -6.64e-04),
    9: (-197.0, -5.89e-02, 4.05e-02, -3.07e-02, 1.08e-02, 6.41e-04, -1.39e-03, 2.79e-04),
    10: (-66.3, -2.01e-02, -1.54e-02, 3.86e-02, -4.2e-02, 1.88e-02, -3.91e-03, 3.18e-04),
    11: (-19.0, -1.02e-01, 5.53e-02, 1.48e-02, -3.26e-02, 1.44e-02, -2.69e-03, 1.87e-04),
    12: (-16.0, 2.88e-02, -1.04e-01, 9.02e-02, -4.14e-02, 9.79e-03, -1.16e-03, 5.61e-05),
    13: (-214.0, 8.04e-02, -1.27e-01, 7.58e-02, -2.53e-02, 4.73e-03, -4.58e-04, 1.78e-05),
    14: (-30.9, -1.49e-01, 4.71e-02, -5.04e-03, -1.82e-04, 8.7e-05, -7.02e-06, 1.86e-07),
    15: (-6.29, -8.9e-02, 3.5e-02, -8.28e-03, 1.17e-03, -9.66e-05, 4.39e-06, -8.64e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11137578B2/embodiment-2")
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
