"""US8514500B2/embodiment-9: miniature camera lens, 5 elements, 4.34 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.34 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.189, None),  # 1: stop
    (1.58183, 0.611, (1.544, 55.9)),
    (13.4447, 0.161, None),
    (-22.8928, 0.25, (1.65, 21.4)),
    (8.4573, 0.79, None),  # 5
    (-0.82646, 0.385, (1.544, 55.9)),
    (-0.84574, 0.089, None),
    (2.36039, 0.588, (1.65, 21.4)),
    (1.47103, 0.246, None),
    (16.331, 0.658, (1.544, 55.9)),  # 10
    (-18.0466, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.68, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.880749, 1.16319e-02, -1.11639e-02, 6.93713e-03, -1.62292e-01, 2.47648e-01, -2.03144e-01, 2.6968e-02),
    3: (-1.0, -1.02491e-01, -4.72969e-02, -1.57819e-03, -3.18702e-02, -1.84716e-03, 6.34753e-02, -5.25668e-02),
    4: (-1.0, -3.44443e-02, 8.74096e-02, -4.02577e-02, -9.7967e-02, 2.15725e-01, -9.68095e-02, 6.11509e-03),
    5: (-167.828, 1.08956e-01, 4.95734e-02, 1.17689e-01, -1.16951e-01, -1.13455e-01, 2.84027e-01, -1.20463e-01),
    6: (-3.47566, -4.01874e-01, 1.83391e-01, 1.69089e-01, 1.21017e-02, -5.25765e-01, 6.69946e-01, -3.10704e-01),
    7: (-1.24664, -3.32395e-02, -3.98701e-02, 4.37933e-02, 7.11457e-02, -2.38263e-02, -3.89798e-02, 1.70098e-02),
    8: (-22.8709, -7.66563e-02, 3.28273e-02, -1.13886e-02, 1.01319e-03, 1.91759e-04, -2.29607e-05, 0.0),
    9: (-9.19283, -5.95099e-02, 1.98922e-02, -6.16864e-03, 8.28222e-04, -9.75291e-07, -7.5197e-06, 0.0),
    10: (-5.39855, -3.94108e-03, 7.62435e-05, 2.8837e-04, -1.01778e-05, -6.18699e-06, 0.0, 0.0),
    11: (-67.1598, -1.05674e-02, 3.04736e-03, -9.55262e-05, -2.65072e-05, -7.49131e-07, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8514500B2/embodiment-9")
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
