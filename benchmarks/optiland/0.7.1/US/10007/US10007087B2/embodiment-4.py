"""US10007087B2/embodiment-4: miniature camera lens, 3 elements, 3.561 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.561 / 1
HALF_FIELD = 32.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.771079733, 8.0, (1.661, 20.4)),  # 1
    (2.285277844, 9.861, None),
    (INF, 0.0, None),  # 3: stop
    (12.23230388, 5.162, (1.565, 58)),
    (-6.68553245, 1.487, None),  # 5
    (3.148119285, 4.059, (1.565, 58)),
    (-7.977826284, 0.45, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 0.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.4601079, 1.342732e-06, 1.341831e-06, 3.379029e-08, -4.453782e-10),
    2: (-1.013778, 1.28773e-03, 8.779448e-04, -6.194228e-05, 1.906671e-06),
    4: (-3.164093, -2.774738e-03, -5.294422e-04, 9.450076e-05, -1.45191e-05),
    5: (1.981918, -6.109795e-03, 6.966166e-04, -5.164368e-05, 1.756319e-06),
    6: (-4.089028, 6.555851e-03, -6.57612e-04, 4.888218e-05, -2.427845e-06),
    7: (3.866888, 2.171782e-02, -3.053274e-03, 1.629365e-04, -2.279936e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10007087B2/embodiment-4")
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
