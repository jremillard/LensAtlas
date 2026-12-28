"""US12687701B2/table-11: wide-angle lens, 7 elements, 5.965 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.965 / 1.65
HALF_FIELD = 50.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -7.108, None),  # 1: stop
    (-23.367, 0.896, (1.7738, 47.17)),
    (12.886, 2.364, None),
    (-5.808, 4.563, (1.497, 81.59)),
    (-7.683, 0.493, None),  # 5
    (11.386, 3.241, (1.6131, 60.61)),
    (-18.807, 1.633, None),
    (10.027, 5.907, (1.497, 81.59)),
    (-7.0, 0.0, None),
    (-7.0, 0.162, (1.7283, 28.31)),  # 10
    (19.0, 0.124, None),
    (24.806, 2.989, (1.5831, 59.46)),
    (-5.547, 0.053, None),
    (4.802, 1.062, (1.8514, 40.07)),
    (2.929, 2.416, None),  # 15
    (INF, 0.9, (1.5168, 64.21)),
    (INF, 0.641, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-47.385, 7.4702e-03, -9.7146e-04, 9.0745e-05, -5.6103e-06, 2.1114e-07, -4.1976e-09, 3.1864e-11),
    3: (-20.943, 1.1135e-02, -7.9966e-04, -4.165e-05, 2.3135e-05, -2.9473e-06, 1.7777e-07, -4.0571e-09),
    12: (-80.759, 1.0367e-03, -8.5443e-05, 5.5987e-06, -1.7741e-07, 4.8118e-09, -4.906e-11, 1.1546e-12),
    13: (-4.2041, 1.7069e-03, -3.265e-05, -1.1058e-06, 3.2326e-07, -1.0667e-08, 1.6901e-10, 1.4007e-14),
    14: (-0.82112, -6.896e-03, 5.2943e-04, -3.653e-05, 1.7793e-06, -4.6268e-08, 5.5543e-10, -2.6612e-12),
    15: (-3.1519, -3.9913e-03, 4.0472e-04, -3.0534e-05, 1.476e-06, -3.7311e-08, 3.4195e-10, 2.2186e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12687701B2/table-11")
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
