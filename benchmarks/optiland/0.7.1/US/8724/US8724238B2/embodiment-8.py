"""US8724238B2/embodiment-8: miniature camera lens, 5 elements, 3.1 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.1 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.07, None),  # 1: stop
    (1.304, 0.548, (1.544, 55.9)),
    (58.823, 0.083, None),
    (-5.901, 0.323, (1.65, 21.4)),
    (-70.771, 0.279, None),  # 5
    (-1.878, 0.571, (1.544, 55.9)),
    (-0.625, 0.169, None),
    (-0.594, 0.259, (1.64, 23.3)),
    (-0.957, 0.403, None),
    (-1.251, 0.315, (1.544, 55.9)),  # 10
    (-38.461, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.19512, -8.7327e-03, 7.5179e-02, -4.1019e-01, 6.6304e-01, -6.1037e-01, -1.6699e+00, 0.0),
    3: (-1.0, -3.8184e-01, -8.3684e-02, -7.3408e-01, 1.3446e-01, 1.2908e+00, -1.2066e+00, 0.0),
    4: (-1.0, -5.5094e-01, 3.2405e-01, -1.5421e+00, 1.9993e+00, 4.0778e-01, -4.7902e-01, 0.0),
    5: (-20.0, -2.7895e-01, 3.3968e-01, -5.6724e-01, -3.0945e-01, 1.1102e+00, -9.8384e-01, 0.0),
    6: (2.2862, -3.2312e-01, 5.4658e-01, -5.4372e-01, -7.4487e-01, -1.2634e+00, 3.319e+00, -2.4223e+00),
    7: (-0.58999, 7.5461e-01, -2.3044e-01, 8.2978e-02, 2.6113e-01, -2.9219e-01, 1.4871e-01, 3.3194e-01),
    8: (-1.9706, 7.0742e-01, -9.608e-01, 8.2171e-01, -5.743e-01, 2.0314e-01, 1.5161e-01, -2.3015e-01),
    9: (-1.2762, 3.5227e-01, -2.696e-01, 1.9411e-01, 4.2681e-02, -8.4395e-02, -4.5579e-02, 3.6588e-02),
    10: (-1.4915, 4.3533e-03, 1.0374e-01, -1.002e-01, 4.5273e-02, 2.3989e-02, -3.0577e-02, 7.5336e-03),
    11: (-1.0, -8.4547e-03, 1.1471e-02, -2.8764e-02, 1.4342e-02, -1.7449e-03, -6.0518e-04, 1.4191e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8724238B2/embodiment-8")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
