"""US12372745B2/embodiment-3: wide-angle lens, 5 elements, 1.911 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.911 / 2.4
HALF_FIELD = 56.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.438, 0.35, (1.71, 55.79)),  # 1
    (2.646, 0.361, None),
    (INF, -0.004, None),  # 3: stop
    (4.432, 0.938, (1.544, 56.114)),
    (-0.885, 0.1, None),  # 5
    (18.08, 0.24, (1.661, 20.37)),
    (1.707, 0.322, None),
    (-2.408, 0.702, (1.544, 56.114)),
    (-0.955, 0.1, None),
    (0.746, 0.3, (1.534, 55.771)),  # 10
    (0.515, 0.503, None),
    (INF, 0.212, (1.517, 64.167)),
    (INF, 0.477, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (99.0, 3.513e-01, -4.4795e-01, 1.0468e+00, -2.1381e+00, 3.2175e+00, -3.0947e+00, 1.7622e+00, -5.3973e-01, 6.8381e-02),
    2: (3.1465, 6.0323e-01, -4.7255e-01, 2.1345e+00, -6.6431e+00, 1.9857e+01, 8.0468e-01, -1.2081e+02, 2.2102e+02, -1.2526e+02),
    4: (-2.9314, -4.3222e-02, 2.1193e+00, -9.1514e+01, 1.9314e+03, -2.3516e+04, 1.689e+05, -7.0441e+05, 1.5694e+06, -1.4373e+06),
    5: (-2.8919, -1.7467e-01, -1.329e+00, 6.0211e+00, -1.2312e+01, 1.8898e+00, 2.9054e+01, -3.2104e+01, -1.1937e+01, 2.2973e+01),
    6: (-99.0, -1.1311e-02, -2.2122e+00, 1.1062e+01, -3.1598e+01, 6.0685e+01, -8.36e+01, 8.1234e+01, -4.977e+01, 1.4001e+01),
    7: (-6.1776, -3.1107e-02, -8.7985e-01, 3.7192e+00, -7.9032e+00, 1.0394e+01, -8.7861e+00, 4.6565e+00, -1.4096e+00, 1.8578e-01),
    8: (-40.718, 3.4367e-02, 1.7748e-02, -5.1562e-01, 1.6593e+00, -2.3453e+00, 1.7998e+00, -7.7268e-01, 1.7066e-01, -1.4582e-02),
    9: (-1.3932, 4.1581e-03, 4.6919e-02, -2.2599e-01, 3.7035e-01, -2.2619e-01, 8.8616e-02, -4.1032e-02, 1.4406e-02, -1.97e-03),
    10: (-2.7149, -1.6653e-01, -4.1495e-01, 7.2054e-01, -5.4875e-01, 2.3948e-01, -6.3234e-02, 1.0011e-02, -8.7756e-04, 3.2832e-05),
    11: (-1.4039, -7.4216e-01, 7.3272e-01, -5.199e-01, 2.7078e-01, -1.0045e-01, 2.5189e-02, -3.9956e-03, 3.5845e-04, -1.3777e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12372745B2/embodiment-3")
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
