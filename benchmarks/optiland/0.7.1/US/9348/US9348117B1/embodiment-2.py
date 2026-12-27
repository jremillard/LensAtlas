"""US9348117B1/embodiment-2: miniature camera lens, 5 elements, 4.16 mm, f/2.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.16 / 2.21

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.31, None),  # 1: stop
    (1.567, 0.501, (1.544, 55.9)),
    (7.726, 0.143, None),
    (2.82, 0.24, (1.64, 23.3)),
    (1.615, 0.431, None),  # 5
    (-171.08, 0.386, (1.544, 55.9)),
    (-3.12, 0.446, None),
    (-0.805, 0.377, (1.64, 23.3)),
    (-1.124, 0.031, None),
    (2.213, 1.228, (1.544, 55.9)),  # 10
    (2.161, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.406, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.056729, -1.4173e-03, 3.4141e-02, -4.4188e-02, -1.8227e-02, 9.6568e-02, -7.3915e-02, 0.0),
    3: (-36.858, -7.9224e-02, 1.2212e-01, -8.9107e-02, -2.0461e-02, 4.2256e-02, -2.9081e-02, 0.0),
    4: (-29.748, -1.0823e-01, 1.2402e-01, 1.3719e-02, -1.6058e-01, 9.3924e-02, 6.5936e-04, 0.0),
    5: (-7.5419, 1.6294e-02, 5.2629e-02, 1.2888e-01, -2.3347e-01, 1.3023e-01, 8.006e-03, 0.0),
    6: (-35.0, -8.0703e-02, -2.8333e-02, 1.5224e-02, -1.9561e-02, -3.0105e-03, 5.1744e-02, -4.2746e-02),
    7: (1.5855, -2.5215e-02, -3.9166e-02, 1.3165e-02, 2.758e-02, -7.9444e-03, -3.3437e-03, 0.0),
    8: (-3.6368, -7.2108e-02, -1.6445e-02, 1.2361e-01, -4.5828e-02, -6.7087e-03, 2.7455e-03, 2.8805e-04),
    9: (-0.73284, 1.0669e-01, -3.1839e-02, 2.3781e-02, 9.6604e-03, -3.2436e-03, -2.6915e-03, 7.7123e-04),
    10: (-21.9, -1.0677e-01, 6.1991e-02, -3.3262e-02, 1.4699e-02, -3.8116e-03, 5.068e-04, -2.7051e-05),
    11: (-10.108, -4.7664e-02, 1.7942e-02, -6.8829e-03, 1.8782e-03, -3.2921e-04, 3.3006e-05, -1.4013e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9348117B1/embodiment-2")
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
