"""US8953256B2/embodiment-1: miniature camera lens, 5 elements, 4.114 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 4.114 / 2.25
HALF_FIELD = 35.54

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.845, 0.607, (1.5346, 56.16)),  # 1
    (-4.394, 0.095, None),  # 2: stop
    (-2.109, 0.28, (1.6355, 23.91)),
    (-320.133, 0.101, None),
    (1.388, 0.28, (1.6355, 23.91)),  # 5
    (1.583, 0.727, None),
    (-2.47, 0.733, (1.5346, 56.16)),
    (-0.977, 0.08, None),
    (-10.888, 0.682, (1.5094, 55.87)),
    (1.378, 0.3, None),  # 10
    (INF, 0.3, (1.5168, 64.17)),
    (INF, 0.817, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.9747, -5.756e-02, 2.002e-02, -1.532e-01, 1.682e-01, -1.595e-01, 4.881e-02, 5.531e-03),
    2: (0.0, 2.349e-02, -8.065e-02, 5.641e-02, -6.549e-02, 2.926e-02, 3.643e-02, -3.078e-02),
    3: (0.0, 3.022e-01, -3.503e-01, 3.165e-01, 7.612e-02, -4.527e-01, 4.778e-01, -1.845e-01),
    4: (0.0, -8.604e-03, 1.116e-02, 1.753e-02, -1.747e-02, 7.247e-02, -5.004e-02, -6.621e-03),
    5: (0.0, -3.013e-01, 1.126e-01, -3.369e-01, 4.998e-01, -2.571e-01, 2.863e-02, -3.037e-03),
    6: (0.0, -1.308e-02, -2.645e-01, 2.232e-01, 2.465e-02, -9.559e-02, 3.916e-02, -5.041e-03),
    7: (0.0, 2.594e-02, 3.287e-03, -3.194e-02, 1.374e-01, -1.82e-01, 1.071e-01, -2.666e-02),
    8: (-0.6302, 2.636e-01, -1.899e-01, 1.494e-01, -3.427e-02, 4.925e-04, -2.252e-03, 9.666e-04),
    9: (0.0, -5.715e-02, 9.65e-03, 1.923e-02, -1.11e-02, 2.512e-03, -2.322e-04, 2.125e-06),
    10: (-8.778, -8.884e-02, 4.785e-02, -2.236e-02, 7.197e-03, -1.491e-03, 1.763e-04, -9.004e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 4: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8953256B2/embodiment-1")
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
