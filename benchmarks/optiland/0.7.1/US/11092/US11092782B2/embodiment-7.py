"""US11092782B2/embodiment-7: wide-angle lens, 7 elements, 2.9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.9 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 46.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.0827, None),  # 1: stop
    (1.9267, 0.5136, (1.546, 56.11)),
    (3.5669, 0.1, None),
    (3.4108, 0.2479, (1.656, 21.52)),
    (4.208, 0.1001, None),  # 5
    (3.0557, 0.2114, (1.656, 21.52)),
    (3.1745, 0.1015, None),
    (3.0271, 0.2105, (1.656, 21.52)),
    (2.4043, 0.1001, None),
    (50.0, 0.8785, (1.546, 56.11)),  # 10
    (-1.1138, 0.1001, None),
    (3.8022, 0.2811, (1.656, 21.52)),
    (2.5367, 0.1323, None),
    (2.9311, 0.296, (1.546, 56.11)),
    (0.9125, 0.5956, None),  # 15
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.1925, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.3029, -3.7785e-02, 6.7372e-01, -8.3423e+00, 4.436e+01, -1.2234e+02, 1.6967e+02, -9.4047e+01, 0.0, 0.0),
    3: (-70.0647, -1.2369e-01, 7.0766e-01, -5.8219e+00, 1.818e+01, -3.1224e+01, 2.7822e+01, -9.8383e+00, 0.0, 0.0),
    4: (-13.9951, -7.1397e-02, 5.7666e-02, -1.5389e+00, 4.533e+00, -8.4918e+00, 8.7874e+00, -3.5398e+00, 0.0, 0.0),
    5: (-50.7473, 3.6925e-02, -1.4167e-01, -1.1943e-01, 3.2391e-01, -7.0879e-01, 7.7306e-01, -2.831e-01, 0.0, 0.0),
    6: (-16.3219, -1.9623e-01, 8.2107e-01, -4.0205e+00, 1.0265e+01, -1.5598e+01, 1.2697e+01, -4.1308e+00, 0.0, 0.0),
    7: (-24.3645, -7.6867e-02, 3.9099e-01, -1.6412e+00, 3.1161e+00, -3.3134e+00, 1.8743e+00, -4.1527e-01, 0.0, 0.0),
    8: (-93.5876, 1.0329e-01, -1.1287e+00, 3.3157e+00, -6.1607e+00, 7.1031e+00, -4.4997e+00, 1.1782e+00, 0.0, 0.0),
    9: (-22.6762, 4.8885e-02, -4.7698e-01, 9.9194e-01, -1.3722e+00, 1.2454e+00, -6.3512e-01, 1.3501e-01, 0.0, 0.0),
    10: (66.4306, 3.5902e-02, 1.3595e-01, -4.5997e-01, 6.3089e-01, -4.3176e-01, 1.4837e-01, -2.1391e-02, 0.0, 0.0),
    11: (-3.0019, -2.8794e-02, -2.3891e-01, 6.3925e-01, -8.6311e-01, 6.761e-01, -2.6796e-01, 4.1145e-02, 0.0, 0.0),
    12: (-101.0183, 2.3106e-01, -8.106e-01, 9.5742e-01, -5.6199e-01, -4.1272e-02, 2.9329e-01, -1.8837e-01, 5.2136e-02, -5.4856e-03),
    13: (-39.4121, 4.5022e-01, -1.1619e+00, 1.4424e+00, -1.1987e+00, 6.7111e-01, -2.4383e-01, 5.4443e-02, -6.7442e-03, 3.5343e-04),
    14: (0.588, -2.4042e-01, 1.3226e-01, -1.5431e-01, 1.5044e-01, -8.154e-02, 2.5299e-02, -4.5379e-03, 4.4005e-04, -1.7932e-05),
    15: (-4.969, -2.1424e-01, 1.6768e-01, -8.835e-02, 3.4855e-02, -1.0679e-02, 2.3576e-03, -3.3534e-04, 2.6765e-05, -8.9918e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11092782B2/embodiment-7")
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
