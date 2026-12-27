"""US9235031B2/embodiment-10: wide-angle lens, 5 elements, 1.913 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.913 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.6858, 0.25, (1.515, 57)),  # 1
    (2.7459, 0.28, None),
    (INF, 0.03, None),  # 3: stop
    (3.9712, 0.35, (1.533, 55.7)),
    (50.0, 0.11, None),  # 5
    (3.4137, 0.25, (1.642, 22)),
    (2.5472, 0.06, None),
    (-20.0, 1.07, (1.544, 56.5)),
    (-0.5044, 0.03, None),
    (1.2814, 0.27, (1.65, 21.4)),  # 10
    (0.4594, 0.44, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.66, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (21.716, 3.3588e-01, -6.4134e-02, -2.5457e-01, 9.0094e-01, 4.43e-01, -1.3572e+00),
    2: (22.66, 5.9588e-01, -3.6948e-01, 8.3602e-01, -1.401e+01, 1.2008e+02, -2.3722e+02),
    4: (6.5121, 1.1444e-01, -1.7783e-01, 8.6413e-01, -2.2865e+00, 1.2063e+00, -5.2525e-01),
    5: (99.0, -5.0716e-01, 5.5747e-01, -1.8442e+00, -4.7149e+00, 2.4472e+00, 1.2323e-01),
    6: (27.197, -9.7277e-01, 6.4272e-01, -5.5069e+00, 2.6617e+00, 3.5406e+01, -1.2598e+02),
    7: (-1.3249, -2.7864e-01, -1.4745e-01, 3.6383e-01, -2.5231e-01, -5.3404e-01, 2.9561e-01),
    8: (30.0, 2.6223e-01, -5.1475e-01, 5.4782e-01, -3.6789e-01, 5.3292e-02, 4.3336e-02),
    9: (-3.7099, -4.7665e-01, 4.5787e-01, -3.9525e-01, 1.5349e-02, 1.0871e-01, 1.0691e-02),
    10: (-6.2069, -2.4964e-01, 8.6247e-02, -1.5108e-01, 4.6258e-02, -8.0978e-03, -2.7103e-04),
    11: (-4.3337, -1.4153e-01, 7.4028e-03, -8.9717e-04, 2.5924e-03, -9.4166e-04, 8.6877e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9235031B2/embodiment-10")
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
