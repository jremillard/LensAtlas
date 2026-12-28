"""US12687701B2/embodiment-3: wide-angle lens, 7 elements, 7.003 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.003 / 1.65
HALF_FIELD = 49.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -5.238, None),  # 1: stop
    (-12.177, 0.459, (1.7738, 47.17)),
    (12.175, 2.139, None),
    (-5.734, 3.283, (1.497, 81.59)),
    (-7.091, 0.05, None),  # 5
    (12.423, 2.303, (1.6131, 60.61)),
    (-24.747, 4.5, None),
    (8.445, 7.477, (1.497, 81.59)),
    (-7.0, 0.0, None),
    (-7.0, 0.36, (1.7283, 28.31)),  # 10
    (19.0, 0.056, None),
    (11.24, 3.921, (1.5831, 59.46)),
    (-10.524, 0.8, None),
    (4.084, 0.655, (1.8514, 40.07)),
    (3.309, 2.754, None),  # 15
    (INF, 0.9, (1.5168, 64.21)),
    (INF, 0.949, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2.1903, 6.3257e-03, -9.8208e-04, 1.0373e-04, -6.4862e-06, 2.0725e-07, -1.8694e-09, -3.3106e-11),
    3: (-1.4695, 6.588e-03, -6.8562e-04, -2.3205e-05, 2.0334e-05, -2.7899e-06, 1.689e-07, -3.947e-09),
    12: (-9.3975, 1.2339e-03, -8.3264e-05, 4.7342e-06, -2.5647e-07, 7.717e-09, -1.2496e-10, 1.0693e-12),
    13: (-3.0514, 1.8348e-03, -1.9236e-05, -3.5781e-06, 1.9387e-07, -6.0264e-09, 1.1212e-10, -8.2573e-13),
    14: (-1.7056, -6.7283e-03, 6.1334e-04, -3.8976e-05, 1.5488e-06, -4.128e-08, 6.7862e-10, -5.3004e-12),
    15: (-3.2312, -5.1016e-03, 4.8689e-04, -3.3914e-05, 1.3876e-06, -3.5274e-08, 5.2358e-10, -3.6088e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12687701B2/embodiment-3")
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
