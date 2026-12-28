"""US10775587B2/table-2: miniature camera lens, 5 elements, 3.894 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.894 / 1.89
HALF_FIELD = 39.535

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.412, None),  # 1: stop
    (1.369, 0.651, (1.5441, 56.12)),
    (6.505, 0.088, None),
    (-55.344, 0.215, (1.847, 23.8)),
    (7.397, 0.435, None),  # 5
    (-8.382, 0.255, (2.024, 20.41)),
    (-10.024, 0.412, None),
    (-6.086, 0.718, (1.5441, 56.12)),
    (-1.087, 0.336, None),
    (-2.583, 0.377, (1.5352, 56.12)),  # 10
    (1.87, 0.363, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.544, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.016377, -7.4167e-03, 7.1564e-02, -1.9975e-01, 3.4608e-01, -3.8271e-01, 2.5458e-01, -8.1415e-02),
    3: (-70.014, 6.2432e-03, -1.5746e-01, 6.461e-01, -1.371e+00, 1.6516e+00, -1.0795e+00, 2.9112e-01),
    4: (99.005, -9.9664e-03, 1.0464e-01, -2.787e-02, -6.2843e-02, 6.7391e-02, -8.9385e-03, -1.6333e-03),
    5: (31.155, -1.5741e-02, 6.6423e-01, -3.185e+00, 9.8108e+00, -1.7071e+01, 1.5582e+01, -5.7877e+00),
    6: (87.074, -1.7794e-01, 3.3579e-01, -1.7536e+00, 5.5376e+00, -1.0168e+01, 9.8691e+00, -3.8933e+00),
    7: (7.8801, -1.3753e-01, 3.7414e-03, 1.5635e-01, -3.9659e-01, 4.2934e-01, -1.8481e-01, 1.9001e-02),
    8: (7.3876, -7.7688e-02, 6.8501e-02, -7.5199e-02, 6.1766e-02, -2.4337e-02, 4.3987e-03, -3.0737e-04),
    9: (-0.85912, 1.5242e-01, -1.3689e-01, 1.0527e-01, -4.3231e-02, 1.071e-02, -1.535e-03, 8.6724e-05),
    10: (-9.8005, -7.3743e-02, 2.7326e-02, -3.2888e-03, 2.3675e-04, -5.6286e-05, 9.382e-06, -5.026e-07),
    11: (-12.909, -6.0845e-02, 2.3231e-02, -7.8839e-03, 1.7405e-03, -2.3914e-04, 1.8924e-05, -6.4883e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10775587B2/table-2")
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
