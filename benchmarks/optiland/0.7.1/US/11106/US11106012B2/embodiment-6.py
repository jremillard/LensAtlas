"""US11106012B2/embodiment-6: wide-angle lens, 6 elements, 2.28 mm, f/2.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.28 / 2.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.55, 0.832, (1.6, 60)),  # 1
    (19.45, 0.366, None),
    (2.465, 0.35, (1.7, 15.5)),
    (2.121, 0.317, None),
    (INF, -0.043, None),  # 5: stop
    (2.624, 0.806, (1.6, 60)),
    (-1.32, -0.079, None),
    (INF, 0.242, None),
    (4.745, 0.25, (1.656, 22.2)),
    (2.21, 0.592, None),  # 10
    (-2.139, 0.686, (1.6, 60)),
    (-1.01, 0.099, None),
    (2.209, 0.34, (1.612, 42.6)),
    (0.759, 0.4, None),
    (INF, 0.145, (1.517, 64.2)),  # 15
    (INF, 0.314, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.7474, 1.524e-01, -9.0978e-02, 5.0513e-02, -1.9346e-02, 4.6831e-03, -6.118e-04, 3.068e-05),
    2: (-5.4214, 2.6852e-01, -1.6184e-02, -5.1073e-01, 1.6336e+00, -2.262e+00, 1.5964e+00, -4.1634e-01),
    3: (-3.7209, 7.0961e-03, -2.6836e-01, 7.4342e-01, -1.2341e+00, 1.8636e+00, -1.9939e+00, 9.2563e-01),
    4: (-18.275, 1.9951e-01, -1.03e+00, 7.0065e+00, -3.091e+01, 8.9576e+01, -1.4478e+02, 9.9733e+01),
    6: (11.649, -1.3269e-01, 3.1114e-01, -5.0814e+00, 3.1114e+01, -1.153e+02, 2.2255e+02, -1.7955e+02),
    7: (0.33861, -1.626e-01, 3.3635e-01, -1.3006e-01, -2.5214e+00, 7.5075e+00, -9.8742e+00, 4.845e+00),
    9: (-17.222, -4.8592e-01, 7.1379e-01, -1.38e+00, 2.2351e+00, -3.2577e+00, 2.4785e+00, -9.1583e-01),
    10: (-0.56112, -3.0662e-01, 3.3621e-01, -2.2873e-01, 1.2704e-01, -1.3184e-01, 1.0785e-01, -3.211e-02),
    11: (1.0308, 1.8684e-01, -3.5907e-01, 4.9478e-01, -5.0815e-01, 3.521e-01, -1.2886e-01, 1.875e-02),
    12: (-1.5441, 3.2431e-01, -5.092e-01, 4.7195e-01, -2.5713e-01, 8.376e-02, -1.5209e-02, 1.1876e-03),
    13: (-73.727, -2.0677e-01, -4.0899e-02, 1.0516e-01, -4.6957e-02, 9.9533e-03, -1.059e-03, 4.5519e-05),
    14: (-6.8451, -1.73e-01, 9.6918e-02, -4.1949e-02, 1.2157e-02, -2.306e-03, 2.568e-04, -1.2351e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106012B2/embodiment-6")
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
