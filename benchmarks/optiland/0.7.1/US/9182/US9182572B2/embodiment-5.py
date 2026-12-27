"""US9182572B2/embodiment-5: miniature camera lens, 5 elements, 2.92 mm, f/2.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.92 / 2.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.117, None),  # 1: stop
    (1.312, 0.377, (1.544, 55.9)),
    (5.002, 0.274, None),
    (-1.369, 0.23, (1.64, 23.3)),
    (-3.95, 0.03, None),  # 5
    (1.555, 0.313, (1.544, 55.9)),
    (-39.275, 0.482, None),
    (-0.572, 0.26, (1.64, 23.3)),
    (-0.863, 0.03, None),
    (0.946, 0.675, (1.535, 55.7)),  # 10
    (1.089, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.375, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0432, -1.3659e-04, 3.8106e-01, -2.7358e+00, 7.1354e+00, -9.9582e+00, 2.0595e+00, 0.0),
    3: (-41.269, -4.2394e-02, -1.5406e+00, 8.3446e+00, -3.5084e+01, 6.7084e+01, -4.7658e+01, 0.0),
    4: (-2.1514, -3.7282e-02, -2.3845e+00, 1.4436e+01, -5.6584e+01, 1.3304e+02, -1.4507e+02, 5.4246e+01),
    5: (14.744, -2.9775e-01, -1.3779e+00, 1.0925e+01, -3.0989e+01, 4.9504e+01, -3.7222e+01, 9.2128e+00),
    6: (-8.7293, -7.1364e-02, -5.1048e-01, 2.5736e+00, -6.4119e+00, 8.8536e+00, -6.8586e+00, 2.2764e+00),
    7: (-12.518, 3.466e-01, -7.584e-01, 3.8488e-01, 9.6497e-01, -2.0088e+00, 1.4371e+00, -3.5879e-01),
    8: (-4.568, -2.7518e-01, 4.9174e-01, -3.9703e-01, 3.7026e-01, -2.5901e-01, 8.6868e-02, -1.0507e-02),
    9: (-4.1681, -1.8257e-01, 1.7481e-01, 1.9717e-01, -2.8542e-01, 1.3627e-01, -3.0278e-02, 2.6594e-03),
    10: (-7.7433, -1.171e-01, 6.2623e-02, -2.9871e-02, 1.0796e-02, -2.3093e-03, 2.5794e-04, -1.1652e-05),
    11: (-5.7354, -6.3195e-02, 1.5223e-02, -2.5114e-03, -2.6451e-04, 1.7157e-04, -2.3947e-05, 1.1708e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9182572B2/embodiment-5")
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
