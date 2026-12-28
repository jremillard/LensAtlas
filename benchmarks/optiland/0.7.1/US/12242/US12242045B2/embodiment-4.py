"""US12242045B2/embodiment-4: wide-angle lens, 7 elements, 2.3 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.3 / 2.4
HALF_FIELD = 57.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (270.967, 0.33, (1.544, 56.11)),  # 1
    (2.05, 0.255, None),
    (1.903, 0.354, (1.661, 20.38)),
    (2.424, 0.331, None),
    (INF, -0.028, None),  # 5: stop
    (4.894, 0.904, (1.544, 56.11)),
    (-2.12, 0.112, None),
    (34.555, 0.278, (1.661, 20.38)),
    (3.287, 0.172, None),
    (4.95, 0.792, (1.537, 54.02)),  # 10
    (6.0, 0.2, None),
    (5.583, 0.902, (1.535, 55.8)),
    (-1.431, 0.1, None),
    (1.168, 0.467, (1.639, 23.52)),
    (0.71, 0.968, None),  # 15
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.153, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (99.0, 1.47e-01, -1.01e-01, 6.8e-02, -2.57e-02, -3.39e-03, 9.8e-03, -4.97e-03, 1.11e-03, -9.37e-05),
    2: (-3.7, 2.44e-01, -1.33e-01, 6.25e-01, -2.56e+00, 7.3e+00, -1.27e+01, 1.3e+01, -7.22e+00, 1.65e+00),
    3: (-8.58, 2.26e-01, -2.13e-01, 1.04e+00, -3.13e+00, 6.49e+00, -8.76e+00, 7.54e+00, -3.73e+00, 7.7e-01),
    4: (2.05, 1.4e-01, 1.41e-01, -1.82e-01, 2.2e+00, -1.1e+01, 3.21e+01, -5.02e+01, 3.92e+01, -1.2e+01),
    6: (14.9, 4.51e-03, 1.01e+00, -1.55e+01, 1.37e+02, -7.4e+02, 2.45e+03, -4.79e+03, 5.08e+03, -2.23e+03),
    7: (-0.355, -1.23e-01, 9.88e-02, -4.18e-01, 1.31e+00, -3.61e+00, 7.26e+00, -9.33e+00, 6.71e+00, -2.03e+00),
    8: (-99.0, -2.13e-01, 3.4e-01, -7.82e-01, 9.26e-01, -1.36e-01, -1.24e+00, 1.75e+00, -1.02e+00, 2.27e-01),
    9: (-3.54, -2.1e-01, 4.73e-01, -8.62e-01, 1.08e+00, -8.91e-01, 4.74e-01, -1.53e-01, 2.66e-02, -1.89e-03),
    10: (3.4, -1.71e-01, 2.11e-01, -1.18e-01, -4.89e-02, 1.39e-01, -1.06e-01, 4.13e-02, -8.17e-03, 6.36e-04),
    11: (0.889, -6.1e-02, -1.67e-01, 3.21e-01, -4.07e-01, 3.46e-01, -1.9e-01, 6.49e-02, -1.23e-02, 9.84e-04),
    12: (-7.57, 1.38e-01, -2.17e-01, 2.29e-01, -1.67e-01, 8.32e-02, -2.75e-02, 5.64e-03, -6.38e-04, 3.01e-05),
    13: (-2.16, 1.18e-01, -8.85e-02, 8.69e-02, -4.56e-02, 1.17e-02, -1.28e-03, -1.55e-05, 1.51e-05, -8.99e-07),
    14: (-2.74, -3.87e-02, -1.66e-01, 1.63e-01, -8.21e-02, 2.52e-02, -4.75e-03, 5.31e-04, -3.18e-05, 7.69e-07),
    15: (-1.53, -3.01e-01, 1.75e-01, -7.33e-02, 2.24e-02, -4.95e-03, 7.61e-04, -7.55e-05, 4.28e-06, -1.04e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12242045B2/embodiment-4")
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
