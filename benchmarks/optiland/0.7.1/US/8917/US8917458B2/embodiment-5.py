"""US8917458B2/embodiment-5: miniature camera lens, 5 elements, 3.03 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.03 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.69799, 0.388, (1.544, 55.9)),  # 1
    (-30.9215, 0.047, None),
    (INF, 0.29, None),  # 3: stop
    (4.1178, 0.283, (1.65, 21.4)),
    (1.62839, 0.207, None),  # 5
    (2.33024, 0.387, (1.544, 55.9)),
    (2.85169, 0.138, None),
    (3.1073, 0.839, (1.53, 55.8)),
    (-1.6581, 0.262, None),
    (1.48097, 0.427, (1.544, 55.9)),  # 10
    (0.73014, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.309, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-20.0, 1.14693e-01, -1.93884e-01, 2.52435e-01, -2.49278e-01, 3.40703e-02, -2.4479e-02),
    2: (-1.0, -6.57789e-02, 1.26154e-02, -3.7096e-02, -5.16109e-02, -8.40709e-02, 1.78476e-03),
    4: (-13.9551, -3.04895e-01, 4.57847e-02, 2.79048e-01, -1.00473e+00, 8.26479e-01, -3.8975e-01),
    5: (-10.7338, -1.06573e-01, -1.13632e-01, 2.25066e-01, -4.98317e-01, 3.03742e-01, -6.81911e-02),
    6: (1.99784, -2.11858e-01, 6.49751e-03, 2.44403e-01, -4.70846e-01, 2.03258e-01, 2.27958e-02),
    7: (-20.0, -1.86483e-01, -8.30706e-02, 1.18486e-01, -6.83366e-02, 4.33975e-02, 4.14685e-05),
    8: (0.15563, -6.03089e-02, 3.76148e-02, -2.05615e-01, 3.11609e-01, -1.69254e-01, 3.14319e-02),
    9: (-3.84187, -1.23431e-02, 1.56218e-01, -1.2506e-01, 6.52359e-02, -1.77332e-02, 1.45742e-03),
    10: (-13.4467, -2.22038e-01, 1.35161e-02, 4.37304e-02, -1.30929e-02, -4.77009e-03, 1.74076e-03),
    11: (-3.61967, -1.60301e-01, 6.69638e-02, -1.87737e-02, 2.0354e-03, 5.76122e-05, -2.24098e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8917458B2/embodiment-5")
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
