"""US10598899B2/embodiment-3: miniature camera lens, 6 elements, 3.843 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.843 / 2
HALF_FIELD = 39.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.35, None),  # 1: stop
    (1.43095, 0.571, (1.5441, 56.04)),
    (8.47348, 0.069, None),
    (9.26762, 0.237, (1.6606, 20.4)),
    (3.1063, 0.199, None),  # 5
    (10.79963, 0.395, (1.5441, 56.04)),
    (16.55943, 0.123, None),
    (7.54832, 0.297, (1.6398, 23.27)),
    (4.88656, 0.269, None),
    (7.01352, 0.556, (1.5441, 56.04)),  # 10
    (-2.21482, 0.531, None),
    (-1.8157, 0.349, (1.5441, 56.04)),
    (4.04127, 0.4, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.187, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.12387, -1.7564e-02, 1.0869e-01, -3.2413e-01, 5e-01, -4.4666e-01, 2.0145e-01, -5.1835e-02),
    3: (-67.679, -1.2837e-01, 2.2016e-01, -4.7366e-01, 1.3087e+00, -2.4376e+00, 2.252e+00, -8.1169e-01),
    4: (-39.228, -1.9407e-01, 2.8836e-01, -7.1262e-03, 2.4867e-01, -1.6329e+00, 2.3914e+00, -1.0941e+00),
    5: (-3.6858, -1.4707e-01, 4.8424e-01, -9.771e-01, 2.0794e+00, -3.2386e+00, 2.5664e+00, -3.996e-01),
    6: (-14.209, -1.2396e-01, 1.0416e-01, -9.9619e-01, 2.3786e+00, -1.9283e+00, -1.3858e+00, 2.3508e+00),
    7: (-1062.1, -3.6571e-01, 1.0954e+00, -3.3211e+00, 5.3354e+00, -4.8708e+00, 2.3764e+00, -4.54e-01),
    8: (-117.58, -6.1002e-01, 1.5318e+00, -3.6691e+00, 5.616e+00, -5.4344e+00, 3.2891e+00, -9.9413e-01),
    9: (0.82978, -5.1907e-01, 7.7822e-01, -1.044e+00, 8.4423e-01, -2.1249e-01, -1.0051e-01, 4.9708e-02),
    10: (-60.803, -1.8677e-01, 2.0047e-02, 1.8694e-02, -5.4403e-02, 4.6253e-02, -1.5829e-02, 2.16e-03),
    11: (-5.9224, -3.4395e-02, -5.2087e-02, 7.3349e-02, -2.7852e-02, 2.903e-03, 4.5504e-04, -9.9737e-05),
    12: (-5.0561, -2.2966e-01, 1.6954e-01, -5.7179e-02, 1.1936e-02, -1.6863e-03, 1.495e-04, -6.0575e-06),
    13: (-54.583, -1.0465e-01, 6.7731e-02, -3.0346e-02, 8.5489e-03, -1.4884e-03, 1.4432e-04, -5.9011e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10598899B2/embodiment-3")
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
