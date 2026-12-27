"""US9581789B2/embodiment-6: miniature camera lens, 5 elements, 5.63 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.63 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.42, 0.805, (1.544, 55.9)),  # 1
    (-29.294, 0.03, None),
    (-26.105, 0.3, (1.544, 55.9)),
    (65.746, 0.034, None),
    (INF, 0.23, None),  # 5: stop
    (-2.06, 0.96, (1.65, 21.4)),
    (-3.454, 0.03, None),
    (-11.175, 0.18, (1.544, 55.9)),
    (7.375, 1.079, None),
    (-2.624, 0.486, (1.535, 55.7)),  # 10
    (-13.737, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.613, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.5525, 2.5908e-01, -2.486e-01, 2.4502e-01, -1.9651e-01, 9.153e-02, -2.7692e-02),
    2: (-90.0, -1.0176e-01, 1.2149e-01, -3.7443e-02, -8.1243e-02, 5.261e-02, -8.6777e-03),
    3: (90.0, -2.2507e-02, 1.5894e-01, 6.1127e-01, -2.5563e+00, 3.5226e+00, -1.7175e+00),
    4: (-90.0, 9.9487e-02, -4.6635e-02, 1.095e+00, -5.342e+00, 9.2193e+00, -6.2623e+00),
    6: (-11.82, -1.7711e-01, 1.4276e-01, -4.0957e-01, 7.8243e-01, -1.33e+00, 0.0),
    7: (-27.302, -3.4405e-01, 1.437e+00, -3.6422e+00, 4.8817e+00, -2.4609e+00, 0.0),
    8: (63.204, -1.9135e-01, 1.1529e+00, -2.7328e+00, 1.709e+00, 1.6877e+00, -1.8135e+00),
    9: (-30.076, 1.5934e-01, 1.8628e-01, -9.5543e-01, 1.1924e+00, -6.5961e-01, 1.4384e-01),
    10: (-29.58, -1.8552e-01, 1.7365e-01, -5.4917e-02, 1.2614e-03, -1.8595e-03, 1.146e-03),
    11: (-75.487, -8.2054e-02, 1.8673e-02, 1.4135e-02, -9.8563e-03, 1.8156e-03, -1.2427e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9581789B2/embodiment-6")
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
