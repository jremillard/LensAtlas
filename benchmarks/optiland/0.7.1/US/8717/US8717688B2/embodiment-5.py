"""US8717688B2/embodiment-5: miniature camera lens, 5 elements, 2.87 mm, f/2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.87 / 2.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.123, None),  # 1: stop
    (1.462, 0.557, (1.543, 56.5)),
    (-23.03, 0.241, None),
    (-1.042, 0.23, (1.64, 23.3)),
    (-2.247, 0.081, None),  # 5
    (2.371, 0.361, (1.544, 55.9)),
    (-5.343, 0.39, None),
    (-0.942, 0.376, (1.544, 55.9)),
    (-0.862, 0.281, None),
    (1.925, 0.408, (1.535, 56.3)),  # 10
    (0.846, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.263, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.6705, 1.1182e-02, 1.8833e-01, -1.2956e+00, 3.0336e+00, -4.0854e+00, 1.3267e+00),
    3: (-1.0, -1.6797e-01, -2.9849e-01, 3.2084e-01, -1.4132e+00, 2.1945e+00, -1.1185e+00),
    4: (-2.3155, 7.049e-02, 6.348e-02, -8.063e-01, 9.6818e-01, 7.3399e-01, -7.7139e-01),
    5: (-4.8356, 2.8689e-02, 5.6755e-01, -8.6484e-01, -2.4468e-01, 1.7484e+00, -1.2317e+00),
    6: (-22.126, -1.8564e-01, 4.344e-01, -1.7314e+00, 4.2004e+00, -7.1276e+00, 4.1872e+00),
    7: (-19.772, -9.3947e-02, -3.5266e-01, 1.2034e+00, -1.8855e+00, 9.7116e-01, 6.7162e-02),
    8: (-1.2247, 4.0203e-03, -3.9768e-01, 5.2237e-01, 9.5966e-01, -1.4857e+00, 5.1118e-01),
    9: (-3.4296, -3.6426e-01, 5.5745e-01, -9.6248e-01, 1.3938e+00, -9.0335e-01, 2.0358e-01),
    10: (-33.419, -1.7746e-01, -5.9797e-04, 9.1457e-02, -8.8856e-02, 3.4944e-02, -4.704e-03),
    11: (-5.415, -1.6571e-01, 1.3102e-01, -8.3312e-02, 3.2004e-02, -7.1817e-03, 6.9932e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8717688B2/embodiment-5")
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
