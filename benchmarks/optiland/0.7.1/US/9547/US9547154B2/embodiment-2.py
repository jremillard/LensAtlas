"""US9547154B2/embodiment-2: miniature camera lens, 4 elements, 2.352 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.352 / 1.8
HALF_FIELD = 44.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (1.938213716, 0.671, (1.544, 56.09)),
    (-13.86250007, -0.002, None),
    (INF, 0.238, None),
    (-10.24620787, 0.223, (1.642, 22.46)),  # 5
    (18.62755924, 0.16, None),
    (-0.850575158, 0.483, (1.544, 56.09)),
    (-0.634626709, 0.026, None),
    (1.326898506, 0.503, (1.544, 56.09)),
    (0.811386372, 0.323, None),  # 10
    (INF, 0.2, (1.517, 64.13)),
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-21.77737, 3.966765e-01, -1.795462e+00, 7.459632e+00, -2.276732e+01, 3.884892e+01, -2.873114e+01, 0.0, 0.0, 0.0),
    3: (-1.0231, -4.104819e-01, 3.881327e-01, -2.566679e+00, 6.682022e+00, -8.258319e+00, 3.37603e+00, 0.0, 0.0, 0.0),
    5: (-0.7599347, -9.969493e-01, 1.384998e+00, -1.688135e+01, 6.177807e+01, -8.855541e+01, 4.49446e+01, 0.0, 0.0, 0.0),
    6: (-89.04065, -2.819491e-01, 5.198925e-01, -3.27679e+00, 6.622781e+00, -5.332789e+00, 1.447432e+00, 0.0, 0.0, 0.0),
    7: (-0.3319907, 9.371477e-01, 5.954294e-01, -2.960255e+00, -3.996158e-01, 9.46709e+00, -1.050707e+01, 3.619412e+00, 0.0, 0.0),
    8: (-3.433203, -5.081457e-01, -2.855486e-01, 9.830284e+00, -4.553455e+01, 1.139317e+02, -1.697212e+02, 1.497546e+02, -7.178255e+01, 1.431978e+01),
    9: (-0.234334, -2.848821e-01, 1.084163e-03, 1.326129e-01, -1.356432e-01, -7.005224e-02, 2.29625e-01, -1.796832e-01, 6.235645e-02, -8.333592e-03),
    10: (-6.18201, -5.124499e-02, 2.352778e-02, -1.229831e-01, 2.146638e-01, -2.037958e-01, 1.14431e-01, -3.771172e-02, 6.71857e-03, -4.992218e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9547154B2/embodiment-2")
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
