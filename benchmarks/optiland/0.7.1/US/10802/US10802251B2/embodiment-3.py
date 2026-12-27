"""US10802251B2/embodiment-3: miniature camera lens, 5 elements, 9.71 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 9.71 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.221, 1.648, (1.545, 56)),  # 1
    (-3.525, -0.29, None),
    (INF, 0.395, None),  # 3: stop
    (-2.422, 1.304, (1.582, 30.2)),
    (-23.497, 0.178, None),  # 5
    (7.025, 1.22, (1.65, 21.5)),
    (18.785, 0.272, None),
    (-5.578, 0.601, (1.639, 23.5)),
    (-12.09, 0.443, None),
    (-12.634, 0.619, (1.559, 40.4)),  # 10
    (13.493, 1.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.682, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.1965, -2.9302e-03, -1.811e-03, 8.22e-04, -5.2381e-04, 1.1515e-04, -1.248e-05, 0.0),
    2: (-1.9743, 2.1169e-02, -9.3091e-03, 2.6509e-03, -1.2849e-03, 4.5374e-04, -6.2452e-05, 0.0),
    4: (-2.0928, 5.6333e-02, -2.4195e-02, 8.2011e-03, -2.4106e-03, 6.2247e-04, -7.9879e-05, 0.0),
    5: (-14.55, 5.8327e-02, -5.7175e-02, 2.6372e-02, -5.0679e-03, -3.7894e-04, 1.8863e-04, 0.0),
    6: (7.5337, 1.277e-02, -5.7611e-02, 3.8114e-02, -1.2187e-02, 1.5618e-03, -2.5143e-05, 0.0),
    7: (-4.4314, -2.2787e-02, -1.037e-01, 1.6901e-01, -1.0814e-01, 3.0253e-02, -2.9832e-03, 0.0),
    8: (-3.2468, -5.7539e-03, -1.5889e-01, 3.2453e-01, -2.5139e-01, 8.3758e-02, -9.9949e-03, -2.6125e-05),
    9: (49.993, 5.0354e-03, -1.0032e-01, 2.4584e-01, -2.1782e-01, 9.1192e-02, -1.869e-02, 1.5911e-03),
    10: (-27.703, -8.5672e-02, -6.3909e-02, 1.6228e-01, -1.3515e-01, 5.484e-02, -1.1581e-02, 1.1057e-03),
    11: (47.913, -6.7363e-02, 2.2779e-03, 2.5165e-02, -2.2088e-02, 8.7131e-03, -1.6725e-03, 1.2538e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10802251B2/embodiment-3")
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
