"""US9606327B2/embodiment-1: wide-angle lens, 6 elements, 1.38 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.38 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (-14.847, 0.24, (1.514, 56.8)),  # 1
    (1.481, 0.629, None),
    (INF, 0.013, None),  # 3: stop
    (3.731, 0.22, (1.65, 21.5)),
    (3.737, 0.051, None),  # 5
    (-2.993, 0.427, (1.544, 55.9)),
    (-1.043, 0.035, None),
    (1.36, 0.741, (1.544, 55.9)),
    (-0.855, 0.081, None),
    (-0.58, 0.25, (1.639, 23.5)),  # 10
    (-1.913, 0.411, None),
    (1.683, 0.358, (1.639, 23.5)),
    (1.637, 0.35, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.176, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, 9.6006e-01, -2.0471e+00, 3.4102e+00, -3.4988e+00, 1.9497e+00, -4.5815e-01, 0.0),
    2: (-48.502, 2.6386e+00, -7.8023e+00, 1.9121e+01, -1.8369e+01, 0.0, 0.0, 0.0),
    4: (-50.0, -5.5614e-01, -4.1588e+00, 1.5111e+01, -7.3505e+01, 0.0, 0.0, 0.0),
    5: (-90.0, 1.8541e-01, -3.2258e+00, 4.882e+00, -3.0208e-01, -3.2919e+01, 0.0, 0.0),
    6: (-10.304, 7.492e-01, -4.7732e-01, 5.1562e+00, -1.8503e+01, 2.0568e+01, 0.0, 0.0),
    7: (-0.65826, -1.24e+00, 8.8325e+00, -3.8482e+01, 9.6977e+01, -8.509e+01, 0.0, 0.0),
    8: (-37.471, 3.6186e-01, -8.9405e-01, 1.3113e+00, -6.6689e-01, 0.0, 0.0, 0.0),
    9: (-0.16551, 1.8905e+00, -6.8344e+00, 1.3503e+01, -1.3341e+01, 6.0705e+00, 0.0, 0.0),
    10: (-3.6879, 1.7988e+00, -7.0604e+00, 1.3558e+01, -1.6084e+01, 1.1554e+01, -3.5506e+00, 0.0),
    11: (-1.285, 1.0507e+00, -1.2741e+00, 4.1042e-01, 4.2292e-01, -4.4054e-01, 1.1692e-01, 0.0),
    12: (-90.0, 5.4696e-01, -5.0932e+00, 1.5722e+01, -2.8627e+01, 3.0503e+01, -1.736e+01, 3.9876e+00),
    13: (-1.0, -1.185e-01, -7.379e-01, 1.6876e+00, -1.9974e+00, 1.3321e+00, -4.7199e-01, 6.873e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9606327B2/embodiment-1")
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
