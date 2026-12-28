"""US12585086B2/embodiment-1: camera lens, 4 elements, 11.344 mm, f/5.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 11.344 / 5.17
HALF_FIELD = 28.085

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -9.554, None),  # 1: stop
    (3.8, 1.534, (1.4969, 81.52)),
    (2.553, 11.074, None),
    (11.293, 1.824, (1.6192, 63.85)),
    (-7.641, 0.862, None),  # 5
    (-22.804, 1.893, (1.804, 76.62)),
    (-6.117, 0.0, None),
    (-6.117, 2.998, (1.6989, 30.05)),
    (24.974, 8.834, None),
    (INF, 0.9, (1.5168, 64.21)),  # 10
    (INF, 0.081, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.53067, -1.5941e-03, 8.5255e-06, -1.3595e-05, 7.5269e-07, -1.7538e-08, 1.1111e-10),
    3: (-0.61143, -2.7294e-03, 5.0415e-05, -7.0192e-05, 6.1402e-06, -2.5268e-07, 2.212e-09),
    4: (-1.7096, -1.7174e-04, 9.6406e-06, 7.1006e-09, 5.4168e-07, -9.3055e-08, 5.7578e-09),
    5: (-3.1265, -4.0643e-04, 3.9021e-05, -8.1945e-06, 1.9513e-06, -2.08e-07, 9.1076e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12585086B2/embodiment-1")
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
