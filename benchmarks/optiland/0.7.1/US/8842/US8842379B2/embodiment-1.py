"""US8842379B2/embodiment-1: wide-angle lens, 4 elements, 1.61 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.61 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.077, 0.501, (1.634, 23.8)),  # 1
    (0.671, 0.225, None),
    (INF, 0.006, None),  # 3: stop
    (2.658, 0.711, (1.544, 55.9)),
    (-0.623, 0.117, None),  # 5
    (-0.268, 0.25, (1.634, 23.8)),
    (-0.627, 0.03, None),
    (0.628, 0.523, (1.544, 55.9)),
    (5.999, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.471, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-7.5726, 8.4874e-01, -1.2143e+00, 2.2627e+00, -1.3009e+00, 0.0),
    2: (0.43424, 2.4433e-01, 1.564e+00, 7.4184e+00, -8.851e+01, 0.0),
    4: (-3.8442, -9.9473e-02, -1.0976e+00, -9.1732e+00, 2.2519e+01, 0.0),
    5: (-1.0381, -3.0549e-01, -9.566e-01, -3.4625e+00, 7.2677e+00, 0.0),
    6: (-2.3587, -1.013e+00, 9.372e-01, 2.9217e+00, 9.2373e+00, -1.8398e+01),
    7: (-0.72075, 4.9129e-01, -6.4154e-01, 1.8828e+00, -3.9703e-01, 0.0),
    8: (-8.3039, -2.1133e-01, -7.5845e-02, 2.7716e-01, -2.4232e-01, 0.0),
    9: (1.0, -2.6466e-01, 1.3751e-01, -1.007e-02, -3.3634e-02, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8842379B2/embodiment-1")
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
