"""US11099358B2/embodiment-10: wide-angle lens, 6 elements, 2.38 mm, f/1.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.38 / 1.97

ROWS = [  # radius, thickness, (index, Abbe number)
    (-25.458, 0.231, (1.545, 56.1)),  # 1
    (4.372, 0.482, None),
    (INF, -0.008, None),  # 3: stop
    (4.324, 0.768, (1.545, 56.1)),
    (-1.359, -0.145, None),  # 5
    (INF, 0.18, None),
    (3.015, 0.23, (1.639, 23.5)),
    (1.388, 0.298, None),
    (200.0, 1.209, (1.545, 56.1)),
    (-0.993, 0.056, None),  # 10
    (-12.28, 0.312, (1.614, 26)),
    (-6.198, 0.221, None),
    (-8.546, 0.321, (1.614, 26)),
    (1.136, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.274, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-80.767, 4.4665e-01, -3.7483e-01, 2.7278e-01, -2.845e-03, -1.5756e-01, 5.6938e-02, 0.0, 0.0, 0.0),
    2: (22.221, 6.0613e-01, -6.1515e-02, -1.2298e+00, 4.5533e+00, -4.6228e+00, 5.4786e-01, 0.0, 0.0, 0.0),
    4: (-0.59878, 4.9519e-02, -7.1726e-02, 2.8553e-02, -4.3666e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-1.5052, 6.5987e-03, -1.2907e-03, -6.9989e-01, 9.2126e-01, -5.3423e-01, 0.0, 0.0, 0.0, 0.0),
    7: (-23.4, -2.531e-01, 6.9368e-01, -1.9841e+00, 3.0343e+00, -2.8573e+00, 1.2538e+00, 0.0, 0.0, 0.0),
    8: (-3.5131, -3.4381e-01, 8.7342e-01, -1.6353e+00, 1.8934e+00, -1.2536e+00, 3.6813e-01, 0.0, 0.0, 0.0),
    9: (-99.0, 4.3692e-02, 2.3466e-02, -1.3143e-01, 2.4808e-01, -2.2184e-01, 9.6377e-02, -1.6239e-02, 0.0, 0.0),
    10: (-0.99318, 1.9861e-01, -5.6109e-02, -1.8723e-01, 2.5389e-01, -1.5618e-01, 5.3328e-02, -7.5184e-03, 0.0, 0.0),
    11: (-6.54, -1.8238e-01, 6.6382e-01, -1.0224e+00, 7.8261e-01, -3.656e-01, 9.2453e-02, -8.6179e-03, 0.0, 0.0),
    12: (-7.6713, -2.007e-01, 6.1453e-01, -7.4028e-01, 4.5604e-01, -1.541e-01, 2.6965e-02, -1.5234e-03, -1.8447e-04, 2.2918e-05),
    13: (11.451, -1.5589e-01, -1.4426e-02, 1.1207e-01, -6.808e-02, 1.9939e-02, -3.2327e-03, 2.7986e-04, -1.0141e-05, 0.0),
    14: (-0.92969, -4.5461e-01, 3.2973e-01, -1.8487e-01, 7.4607e-02, -2.1122e-02, 4.0325e-03, -4.892e-04, 3.3881e-05, -1.0182e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11099358B2/embodiment-10")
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
