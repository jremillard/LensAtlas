"""US12038565B2/example-3: wide-angle lens, 7 elements, 4.05 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 4.05 / 2.8
HALF_FIELD = 70.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (670.0, 1.0, (1.639, 55.2)),  # 1
    (15.16, 0.71, None),
    (4.18, 1.46, (1.851, 40.1)),
    (5.24, 1.67, None),
    (-40.74, 1.0, (1.883, 40.8)),  # 5
    (4.57, 1.73, None),
    (14.62, 2.0, (1.654, 39.7)),
    (-5.03, 3.67, None),
    (INF, 0.1, None),  # 9: stop
    (2223.65, 1.28, (1.487, 70.2)),  # 10
    (-2.28, 0.37, None),
    (-2.04, 0.5, (1.946, 18)),
    (-4.75, 1.34, None),
    (4.46, 2.63, (1.583, 59.5)),
    (-4.13, 0.3, None),  # 15
    (INF, 0.65, (1.56, 56)),
    (INF, 1.64, None),
    (INF, 0.3, (1.5, 63)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.33e-03, -1.25e-04, 2.08e-06, -1.87e-08, 1.12e-10, -4.14e-13),
    2: (9.92365612, -7.55e-03, 1.66e-03, -1.3e-04, 6.27e-06, -1.99e-07, 3.14e-09),
    3: (-4.3820869, -3.68e-03, 1.08e-03, -4.38e-05, -1.77e-06, 9.82e-08, 0.0),
    14: (0.0, -5.98e-04, -1.39e-03, 2.02e-04, -1.9e-05, 7.65e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12038565B2/example-3")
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
