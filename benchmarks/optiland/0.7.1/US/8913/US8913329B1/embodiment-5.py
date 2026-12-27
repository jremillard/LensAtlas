"""US8913329B1/embodiment-5: miniature camera lens, 5 elements, 2.66 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.66 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.253, 0.465, (1.544, 55.9)),  # 1
    (4.62, 0.058, None),
    (INF, 0.155, None),  # 3: stop
    (-4.732, 0.202, (1.639, 23.5)),
    (-5.396, 0.181, None),  # 5
    (14.937, 0.202, (1.639, 23.5)),
    (7.365, 0.145, None),
    (-1.518, 0.681, (1.535, 55.7)),
    (-0.698, 0.03, None),
    (2.349, 0.49, (1.535, 55.7)),  # 10
    (0.708, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.306, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-8.3698, 5.1103e-01, -6.787e-01, 9.1192e-01, -5.4858e-01, -1.3081e-01, 1.5632e-01, 0.0),
    2: (16.036, -2.0548e-02, -3.6764e-02, -4.8884e-01, 1.6328e+00, -2.4191e+00, 1.4373e+00, 0.0),
    4: (-0.52595, -1.1543e-01, -1.9999e-01, 8.0874e-01, -1.8886e+00, 4.5714e+00, -3.2379e+00, 0.0),
    5: (20.0, -2.7406e-01, -1.7656e-02, 1.2874e+00, -6.1393e+00, 1.5954e+01, -1.2476e+01, 0.0),
    6: (20.0, -7.5688e-01, 1.4736e-01, -4.3327e+00, 1.2491e+01, -9.1126e+00, 0.0, 0.0),
    7: (17.283, -1.1685e-01, -1.4942e+00, 6.7669e+00, -1.8397e+01, 3.0118e+01, -2.637e+01, 9.3786e+00),
    8: (-30.0, -3.524e-01, 1.4832e+00, -2.1208e+00, 8.0739e-01, 8.7562e-01, -7.2963e-01, 0.0),
    9: (-3.4193, -5.0968e-01, 9.0582e-01, -1.5169e+00, 1.9081e+00, -1.1153e+00, 2.3159e-01, 0.0),
    10: (-30.0, -3.3516e-01, 2.8896e-01, -1.9031e-01, 8.4647e-02, -1.9144e-02, 1.604e-03, 0.0),
    11: (-5.094, -2.2303e-01, 1.8847e-01, -1.1628e-01, 4.2006e-02, -8.216e-03, 6.6179e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8913329B1/embodiment-5")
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
