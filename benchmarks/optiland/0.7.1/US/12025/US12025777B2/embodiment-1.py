"""US12025777B2/embodiment-1: miniature camera lens, 8 elements, 6.24 mm, f/1.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.24 / 1.66
HALF_FIELD = 43.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (68.042, 0.593, (1.545, 56.1)),  # 1
    (15.399, 0.282, None),
    (3.4, 0.935, (1.545, 56.1)),
    (-89.116, -0.04, None),
    (INF, 0.12, None),  # 5: stop
    (3.702, 0.3, (1.7, 16.5)),
    (2.774, 0.674, None),
    (10.789, 0.4, (1.669, 19.5)),
    (7.305, 0.1, None),
    (12.698, 0.805, (1.544, 56)),  # 10
    (-13.008, 0.68, None),
    (-21.398, 0.45, (1.562, 44.6)),
    (168.255, 0.109, None),
    (2.857, 0.7, (1.544, 56)),
    (4.897, 1.25, None),  # 15
    (4.013, 0.548, (1.534, 56)),
    (1.911, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.293, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.0, -5.0774e-03, 1.0729e-03, 4.4386e-05, -3.191e-05, 4.4469e-06, -2.8978e-07, 7.3357e-09, 0.0, 0.0),
    2: (-52.583, -7.5221e-03, 2.5226e-03, 2.2874e-04, -1.8614e-04, 4.1932e-05, -4.4413e-06, 1.9387e-07, 0.0, 0.0),
    3: (-0.18965, -3.5874e-03, 8.4432e-04, -1.3194e-04, 3.3068e-05, -7.1889e-06, 5.1176e-07, 0.0, 0.0, 0.0),
    4: (-72.946, 8.2367e-04, -3.4245e-03, 1.8186e-03, -5.37e-04, 7.6882e-05, -2.5658e-06, -3.2554e-07, 0.0, 0.0),
    6: (-14.02, 1.1052e-02, -8.9107e-03, 5.3012e-03, -1.756e-03, 3.4314e-04, -3.8909e-05, 2.0154e-06, 0.0, 0.0),
    7: (-5.2511, 3.2459e-03, 1.5919e-03, -6.3353e-04, 6.4713e-04, -2.6297e-04, 4.8558e-05, -3.3606e-06, 0.0, 0.0),
    8: (-16.024, -1.5205e-02, 4.5595e-03, -2.5479e-03, 8.1525e-04, -1.227e-04, 8.5457e-06, 0.0, 0.0, 0.0),
    9: (-7.8497, -1.6631e-02, 2.9121e-03, -6.6559e-04, 3.1189e-05, 1.7159e-05, -1.318e-06, 0.0, 0.0, 0.0),
    10: (-37.05, -3.1077e-03, -1.9817e-03, 1.6727e-03, -4.8051e-04, 6.1031e-05, -2.7097e-06, 0.0, 0.0, 0.0),
    11: (-65.034, -3.3828e-03, -3.5062e-03, 1.4511e-03, -2.7767e-04, 4.3725e-05, -6.8399e-06, 4.8823e-07, 0.0, 0.0),
    12: (38.965, 1.9913e-02, -1.4092e-02, 4.9002e-03, -1.3458e-03, 2.372e-04, -2.2749e-05, 8.7185e-07, 0.0, 0.0),
    13: (-1.0, -1.9074e-02, -1.2785e-03, 2.4389e-03, -1.1938e-03, 2.9672e-04, -4.0569e-05, 2.9421e-06, -8.8472e-08, 0.0),
    14: (-6.8686, 1.4754e-03, -5.3216e-03, 1.6533e-03, -5.2215e-04, 1.1012e-04, -1.3531e-05, 8.7472e-07, -2.2739e-08, 0.0),
    15: (-0.11745, 1.2273e-02, -7.101e-03, 1.2416e-03, -1.285e-04, 8.453e-06, -3.4679e-07, 8.0541e-09, -8.0432e-11, 0.0),
    16: (-19.993, -4.7649e-02, 7.0271e-03, -4.5188e-04, 1.0731e-05, 3.0777e-07, -2.6781e-08, 6.6382e-10, -5.9681e-12, 0.0),
    17: (-4.8087, -2.9593e-02, 6.1991e-03, -9.6441e-04, 1.0779e-04, -8.4131e-06, 4.3073e-07, -1.3489e-08, 2.3263e-10, -1.6901e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12025777B2/embodiment-1")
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
