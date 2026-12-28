"""US10042142B2/embodiment-2: miniature camera lens, 3 elements, 4.464 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.464 / 1
HALF_FIELD = 42.499

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.802480611, 8.0, (1.661, 20.4)),  # 1
    (2.140162426, 6.059, None),
    (INF, 0.0, None),  # 3: stop
    (10.28710123, 4.991, (1.565, 58)),
    (-9.906452863, 1.16, None),  # 5
    (4.168724603, 5.718, (1.565, 58)),
    (-3.28220893, 0.45, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 0.398, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.3861468, 1.949817e-06, 2.450018e-06, -5.204611e-08, 3.916305e-10),
    2: (-2.227273, 1.832989e-02, -4.666365e-04, -2.340765e-05, 5.492639e-06),
    4: (1.304599, -1.473781e-03, -4.518104e-04, 9.780758e-05, -9.290948e-06),
    5: (4.640326, -6.661692e-03, 6.672242e-04, -4.100349e-05, 1.013915e-06),
    6: (-6.46218, 1.629476e-03, -2.311219e-04, 1.367521e-05, -5.144767e-07),
    7: (-8.013691, 1.151132e-03, -8.395231e-05, -7.723201e-07, 3.979201e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10042142B2/embodiment-2")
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
