"""US11391928B2/embodiment-1: telephoto lens, 6 elements, 28 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 28 / 3
HALF_FIELD = 10.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.788, None),  # 1: stop
    (7.384, 2.77, (1.544, 56)),
    (43.943, 1.26, None),
    (13.119, 1.18, (1.679, 18.4)),
    (5.731, 0.536, None),  # 5
    (12.116, 0.55, (1.544, 56)),
    (8.571, 0.437, None),
    (12.931, 2.4, (1.544, 56)),
    (35.658, 0.507, None),
    (28.33, 0.933, (1.686, 18.4)),  # 10
    (-79.199, 0.352, None),
    (4.904, 0.652, (1.544, 56)),
    (3.874, 12.0, None),
    (INF, 0.452, (1.517, 64.2)),
    (INF, 2.528, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.1667, 1.1053e-04, -1.0972e-05, 2.3642e-06, -1.6579e-07, 5.5808e-09, -6.8205e-11, 0.0),
    3: (48.066, 1.8815e-04, 6.7186e-05, -1.4423e-06, -2.87e-07, 2.1608e-08, -4.3755e-10, 0.0),
    4: (-0.80197, -4.0939e-03, 7.0418e-04, -7.4668e-05, 4.6082e-06, -1.4426e-07, 1.7519e-09, 0.0),
    5: (-0.057546, -7.2295e-03, 1.4902e-03, -2.0328e-04, 1.5622e-05, -5.8566e-07, 8.3385e-09, 0.0),
    6: (0.79152, -1.1003e-03, 6.8266e-04, -1.0768e-04, 8.1205e-06, -2.3953e-07, -1.5293e-09, 1.4608e-10),
    7: (0.92372, -4.2017e-05, -1.4908e-05, 1.5668e-06, 5.3741e-08, -6.2742e-09, -4.1941e-11, 0.0),
    8: (2.4485, 1.762e-04, 3.393e-05, 9.1187e-08, 2.9928e-08, 7.289e-09, -4.1307e-10, 0.0),
    9: (50.0, 2.0762e-03, 2.9698e-06, -1.9543e-05, 3.9704e-06, -3.8352e-07, 1.9478e-08, -4.129e-10),
    10: (20.106, 1.9539e-03, -4.8721e-04, 6.8228e-05, -7.4196e-06, 4.7033e-07, -1.2257e-08, 4.8778e-11),
    11: (-90.0, 2.3151e-03, -7.1231e-04, 1.2002e-04, -1.4928e-05, 1.13e-06, -4.3822e-08, 6.7306e-10),
    12: (-6.0373, -6.5626e-04, -5.414e-04, 9.2519e-05, -1.1883e-05, 1.0108e-06, -4.6695e-08, 8.6656e-10),
    13: (-3.951, -2.293e-03, -1.6681e-05, -5.9931e-06, 1.2851e-06, -7.1964e-08, 7.3681e-10, 2.7203e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11391928B2/embodiment-1")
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
