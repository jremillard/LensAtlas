"""US12687701B2/embodiment-5: wide-angle lens, 7 elements, 5.675 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.675 / 1.65
HALF_FIELD = 56.13

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -7.421, None),  # 1: stop
    (-16.261, 0.76, (1.7738, 47.17)),
    (6.87, 1.971, None),
    (-13.315, 4.871, (1.497, 81.59)),
    (-10.891, 0.038, None),  # 5
    (26.516, 1.345, (1.6131, 60.61)),
    (-8.902, 3.955, None),
    (10.841, 3.61, (1.5101, 63.36)),
    (-7.0, 0.0, None),
    (-7.0, 0.137, (1.7283, 28.31)),  # 10
    (19.0, 0.168, None),
    (18.974, 2.566, (1.5831, 59.46)),
    (-4.872, 0.11, None),
    (9.092, 1.294, (1.8514, 40.07)),
    (4.35, 3.35, None),  # 15
    (INF, 0.9, (1.5168, 64.21)),
    (INF, 1.574, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (5.6698, 6.4659e-03, -9.4668e-04, 9.1422e-05, -5.6693e-06, 2.0972e-07, -4.004e-09, 2.734e-11),
    3: (-7.3809, 1.0869e-02, -6.8429e-04, -4.5316e-05, 2.2737e-05, -2.9082e-06, 1.7348e-07, -4.1382e-09),
    12: (4.1397, 1.5291e-03, -9.6824e-05, 7.0373e-06, -3.0574e-07, 8.4299e-09, -1.4736e-10, 1.1642e-12),
    13: (-4.8815, 7.2136e-04, -1.4165e-05, -1.2791e-06, 2.3763e-07, -1.2215e-08, 2.1304e-10, -4.8378e-13),
    14: (0.89244, -6.8073e-03, 6.186e-04, -4.5687e-05, 2.4238e-06, -7.7822e-08, 1.0452e-09, 1.0308e-12),
    15: (-7.0584, -3.9637e-03, 5.2172e-04, -3.7358e-05, 1.7589e-06, -2.9893e-08, -7.5326e-10, 2.8962e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12687701B2/embodiment-5")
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
