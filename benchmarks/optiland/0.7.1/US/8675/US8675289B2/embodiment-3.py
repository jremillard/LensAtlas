"""US8675289B2/embodiment-3: miniature camera lens, 5 elements, 2.88 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.88 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.39373, 0.394, (1.544, 55.9)),
    (5.04, 0.182, None),
    (4.3712, 0.24, (1.64, 23.3)),
    (1.9049, 0.129, None),  # 5
    (15.9975, 0.48, (1.544, 55.9)),
    (-1.45673, 0.338, None),
    (-0.56602, 0.255, (1.64, 23.3)),
    (-0.83717, 0.044, None),
    (1.43531, 0.889, (1.544, 55.9)),  # 10
    (1.21931, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.251, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.185051, -7.77504e-03, 9.9523e-02, -4.15913e-01, 7.5566e-01, -1.10184e+00, 8.55184e-02, 0.0),
    3: (6.3779, -1.89367e-01, 7.60915e-02, -2.96614e-01, -3.97646e-01, 2.45857e-02, -1.22676e-01, 0.0),
    4: (-35.4402, -5.66709e-01, 5.97398e-01, -1.56376e+00, 1.05642e+00, -4.66058e-02, 7.84948e-02, 0.0),
    5: (-15.9011, -2.89351e-01, 3.37796e-01, -5.44509e-01, 1.40429e-01, -3.73841e-02, 1.5283e-02, 0.0),
    6: (3.0, -2.0138e-01, 2.42902e-02, 5.56528e-01, -3.23131e-01, -1.70491e+00, 2.94968e+00, -1.818e+00),
    7: (1.3747, -1.28476e-02, -3.11547e-02, 1.03632e-01, 6.98422e-01, -5.05758e-01, -2.83938e-05, 0.0),
    8: (-2.94475, -2.78727e-02, -7.78204e-01, 1.45683e+00, -1.17693e+00, 1.70758e-01, 4.02431e-01, -4.23905e-01),
    9: (-0.668855, 3.7156e-01, -3.73546e-01, 1.2639e-01, 2.21642e-01, -1.15747e-01, -1.50455e-01, 1.24269e-01),
    10: (-16.7852, -2.33048e-01, 9.49787e-02, -4.97539e-02, 1.31271e-02, 5.80171e-03, -3.6311e-04, -7.23386e-04),
    11: (-6.5712, -8.99262e-02, 4.08789e-02, -1.9013e-02, 5.60792e-03, -9.91278e-04, 8.42196e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8675289B2/embodiment-3")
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
