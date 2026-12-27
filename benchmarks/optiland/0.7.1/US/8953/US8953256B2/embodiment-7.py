"""US8953256B2/embodiment-7: miniature camera lens, 5 elements, 4.027 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 4.027 / 2.25
HALF_FIELD = 35.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.754, 0.62, (1.5094, 55.87)),  # 1
    (-4.905, 0.098, None),  # 2: stop
    (-2.135, 0.28, (1.6355, 23.91)),
    (-317.746, 0.098, None),
    (1.348, 0.28, (1.6355, 23.91)),  # 5
    (1.552, 0.672, None),
    (-2.71, 0.734, (1.5346, 56.16)),
    (-0.983, 0.072, None),
    (-14.519, 0.662, (1.5094, 55.87)),
    (1.357, 0.3, None),  # 10
    (INF, 0.3, (1.5168, 64.17)),
    (INF, 0.87, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.009, -5.811e-02, 2.325e-02, -1.5e-01, 1.695e-01, -1.609e-01, 4.598e-02, 2.857e-03),
    2: (0.0, 2.422e-02, -7.971e-02, 5.86e-02, -6.507e-02, 2.683e-02, 3.317e-02, -2.947e-02),
    3: (0.0, 2.991e-01, -3.516e-01, 3.136e-01, 7.415e-02, -4.539e-01, 4.771e-01, -1.827e-01),
    4: (0.0, 1.361e-03, 1.146e-02, 1.814e-02, -1.785e-02, 7.247e-02, -4.96e-02, -9.621e-03),
    5: (0.0, -3.053e-01, 1.154e-01, -3.447e-01, 4.95e-01, -2.564e-01, 2.948e-02, -3.599e-03),
    6: (0.0, -1.388e-02, -2.703e-01, 2.229e-01, 2.37e-02, -9.698e-02, 3.836e-02, -4.698e-03),
    7: (0.0, 2.672e-02, 7.487e-03, -3.182e-02, 1.367e-01, -1.825e-01, 1.07e-01, -2.583e-02),
    8: (-0.6262, 2.652e-01, -1.904e-01, 1.494e-01, -3.415e-02, 5.199e-04, -2.268e-03, 9.359e-04),
    9: (0.0, -5.757e-02, 9.569e-03, 1.921e-02, -1.111e-02, 2.512e-03, -2.319e-04, 2.393e-06),
    10: (-8.393, -8.762e-02, 4.787e-02, -2.236e-02, 7.198e-03, -1.491e-03, 1.763e-04, -9.003e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 4: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8953256B2/embodiment-7")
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
