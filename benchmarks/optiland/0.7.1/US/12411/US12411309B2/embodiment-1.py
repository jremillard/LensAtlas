"""US12411309B2/embodiment-1: camera lens, 6 elements, 15.378 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 15.378 / 1.6
HALF_FIELD = 17.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -11.331, None),  # 1: stop
    (32.916, 4.0, (1.8017, 40.63)),
    (20.326, 7.381, None),
    (20.0, 4.0, (1.6204, 60.37)),
    (-20.0, 0.07, None),  # 5
    (9.966, 3.479, (1.6204, 60.37)),
    (-63.805, 0.0, None),
    (-63.805, 3.286, (1.7552, 27.55)),
    (7.08, 1.157, None),
    (11.797, 2.06, (1.7995, 42.25)),  # 10
    (28.359, 2.489, None),
    (-11.067, 1.2, (1.5806, 60.08)),
    (-61.773, 0.5, None),
    (INF, 0.5, (1.5233, 54.52)),
    (INF, 0.9, None),  # 15
    (INF, 0.5, (1.5168, 64.17)),
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (15.535, -1.5916e-04, -1.165e-06, 7.0513e-08, -3.9764e-09, 1.2477e-10, -2.3456e-12, 2.3156e-14, -9.4202e-17, 0.0),
    3: (5.5114, -1.4318e-04, -2.5156e-06, 3.4268e-07, -2.6001e-08, 1.1316e-09, -2.722e-11, 2.7022e-13, 1.1422e-15, -3.1389e-17),
    12: (4.3009, -2.8584e-03, 9.23e-05, 3.3162e-06, -1.8944e-06, 3.1786e-07, -3.0783e-08, 1.7802e-09, -5.6882e-11, 7.8442e-13),
    13: (140.51, -3.1288e-03, 6.3162e-05, 1.3332e-05, -3.4145e-06, 4.29e-07, -3.2315e-08, 1.4577e-09, -3.6217e-11, 3.8169e-13),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12411309B2/embodiment-1")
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
