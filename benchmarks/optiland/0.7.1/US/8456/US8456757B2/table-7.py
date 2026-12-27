"""US8456757B2/table-7: miniature camera lens, 5 elements, 4.22 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.22 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.244, None),  # 1: stop
    (1.53212, 0.608, (1.544, 55.9)),
    (-14.8588, 0.118, None),
    (-5.5182, 0.265, (1.634, 23.8)),
    (2.29337, 0.104, None),  # 5
    (1.59322, 0.299, (1.634, 23.8)),
    (2.34215, 0.69, None),
    (-6.166, 0.877, (1.544, 55.9)),
    (-1.08208, 0.431, None),
    (-1.04386, 0.32, (1.535, 56.3)),  # 10
    (-15.748, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.287, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.532692, 2.07819e-02, 2.02691e-02, -2.43208e-02, 4.98362e-02, -3.74048e-02, -1.3033e-03),
    3: (-1.0, 1.14874e-01, -8.36693e-02, 3.50301e-02, -1.17136e-01, 7.05222e-02, -2.77194e-02),
    4: (-52.2131, 2.00311e-01, -1.97508e-01, 5.34796e-02, -8.67911e-02, 5.15597e-02, -1.04289e-02),
    5: (-29.1791, 2.35787e-01, -1.30128e-01, 3.22676e-02, 2.37431e-02, -2.05606e-02, 3.12333e-02),
    6: (-12.8702, 7.86979e-02, -1.09142e-01, 8.14214e-02, -1.74749e-02, -1.06986e-03, -7.07391e-06),
    7: (-11.4269, 3.84993e-02, -1.81995e-02, -2.59908e-02, 2.83792e-02, 1.3464e-02, -1.2022e-02),
    8: (-10.9838, -8.13747e-02, 4.02602e-02, 8.04873e-03, -1.32145e-02, 2.65699e-04, 1.20841e-03),
    9: (-0.834184, 8.33686e-02, -3.52014e-02, 3.64187e-02, -9.02731e-03, -1.03096e-04, 1.04648e-04),
    10: (-2.43008, 8.05382e-02, -3.32655e-02, 7.37456e-03, -6.83008e-04, 1.53919e-05, -1.59129e-06),
    11: (-1.0, 2.19409e-02, -1.97039e-02, 4.06189e-03, -3.56281e-04, -2.84646e-05, 5.53045e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8456757B2/table-7")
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
