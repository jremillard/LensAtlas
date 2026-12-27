"""US9557535B1/embodiment-1: miniature camera lens, 5 elements, 2.59 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.59 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.237, 0.219, (1.544, 55.9)),  # 1
    (-6.861, 0.108, None),
    (INF, -0.066, None),  # 3: stop
    (2.526, 0.337, (1.544, 55.9)),
    (5.013, 0.296, None),  # 5
    (-12.949, 0.293, (1.661, 20.4)),
    (3.312, 0.082, None),
    (6.808, 1.074, (1.544, 55.9)),
    (-0.719, 0.236, None),
    (-82.424, 0.362, (1.535, 55.7)),  # 10
    (0.744, 0.5, None),
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.388, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-8.4755, -4.1211e-02, 2.2556e-01, 3.2147e-01, -1.4588e+00, 2.1388e+00, -1.1471e+00, 0.0),
    2: (-67.452, 1.7877e-01, 5.13e-01, -1.3209e+00, 2.1531e+00, -8.7316e-01, 0.0, 0.0),
    4: (-22.326, 3.3655e-01, 1.1905e-01, -1.5355e+00, 3.1056e+00, -2.4524e+00, 5.1145e-02, 0.0),
    5: (-8.7934, -3.0379e-01, 1.9955e-01, -1.0378e+00, 1.4617e+00, -1.0373e+00, 0.0, 0.0),
    6: (-90.0, -6.7088e-01, 5.8627e-01, -1.9334e+00, 2.8902e+00, -1.0826e+00, 0.0, 0.0),
    7: (-90.0, -1.9193e-01, -1.7601e-01, 7.0522e-01, -7.7287e-01, 3.6604e-01, 0.0, 0.0),
    8: (12.827, -7.1742e-02, 2.23e-01, -7.5122e-01, 1.9048e+00, -2.5684e+00, 1.7185e+00, -4.6184e-01),
    9: (-4.0309, -3.5635e-01, 6.2932e-01, -8.2726e-01, 7.482e-01, -3.2137e-01, 4.9436e-02, 0.0),
    10: (-34.022, -2.0525e-01, 1.3007e-02, 9.0929e-02, -7.4602e-02, 2.5136e-02, -1.5826e-03, -5.0519e-04),
    11: (-5.0057, -1.7029e-01, 1.094e-01, -5.2125e-02, 1.4621e-02, -2.2362e-03, 1.3132e-04, 3.792e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557535B1/embodiment-1")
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
