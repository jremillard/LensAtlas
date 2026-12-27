"""US10690889B2/embodiment-4: miniature camera lens, 5 elements, 5.076 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.076 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.115, None),  # 1: stop
    (2.695825204, 0.858, (1.5441, 56.0637)),
    (-1.968725823, 0.106, None),
    (-1.908157719, 0.35, (1.66099, 20.3809)),
    (-6.884546967, 0.03, None),  # 5
    (-12.09173308, 0.35, (1.5146, 56.5244)),
    (8.899542256, 0.286, None),
    (2.726599853, 0.382, (1.5839, 29.8775)),
    (6.423181412, 1.689, None),
    (-3.414326815, 0.389, (1.5441, 56.0637)),  # 10
    (4.605872502, 0.111, None),
    (INF, 0.15, (1.517, 64.13)),
    (INF, 0.6, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-20.09471, 9.593745e-02, -1.759403e-01, 1.812936e-01, -1.703315e-01, 9.407315e-02, -2.570523e-02, 2.744544e-03),
    3: (-3.643716, -5.911787e-02, 2.047004e-01, -3.319491e-01, 2.820468e-01, -1.367698e-01, 3.604152e-02, -3.988306e-03),
    4: (-2.140148, -6.068142e-02, 5.603119e-01, -9.486122e-01, 9.036805e-01, -4.95266e-01, 1.442476e-01, -1.73699e-02),
    5: (-89.99999, -4.111764e-01, 1.561216e+00, -2.566435e+00, 2.385657e+00, -1.204994e+00, 2.883033e-01, -2.182951e-02),
    6: (85.90596, -4.118792e-01, 1.661715e+00, -2.926805e+00, 2.940174e+00, -1.651272e+00, 4.787677e-01, -5.640435e-02),
    7: (-64.04519, -1.731405e-01, 2.494109e-01, -4.623479e-01, 5.504008e-01, -3.901614e-01, 1.526062e-01, -2.602498e-02),
    8: (2.697702, -2.383311e-01, 1.992464e-01, -2.966243e-01, 3.746156e-01, -2.67206e-01, 9.825622e-02, -1.520797e-02),
    9: (-73.46183, -2.9642e-02, 7.290499e-02, -1.29112e-01, 2.353614e-01, -1.903936e-01, 7.623e+00, -1.116311e-02),
    10: (-49.56248, -4.576107e-01, 4.498254e-01, -4.290746e-01, 2.78768e-01, -1.048129e-01, 9.78e+00, -1.256039e-03),
    11: (-83.56292, -2.10958e-01, 1.297259e-01, -6.6303e+00, 2.049982e-02, -2.352083e-03, 1.998991e-02, 6.710715e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10690889B2/embodiment-4")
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
