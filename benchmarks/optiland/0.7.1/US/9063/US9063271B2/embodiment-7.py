"""US9063271B2/embodiment-7: miniature camera lens, 6 elements, 5.01 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.01 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.27, None),  # 1: stop
    (1.908, 0.68, (1.543, 56.5)),
    (38.232, 0.209, None),
    (-3.056, 0.38, (1.639, 23.5)),
    (-12.254, 0.248, None),  # 5
    (3.726, 0.444, (1.53, 55.8)),
    (-19.186, 0.275, None),
    (-1.878, 0.38, (1.632, 23.4)),
    (-2.597, 0.293, None),
    (-6.729, 0.791, (1.544, 55.9)),  # 10
    (-1.776, 0.35, None),
    (-3.681, 0.449, (1.53, 55.8)),
    (2.614, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.708, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.019671, -6.1624e-03, -9.3806e-03, 1.0091e-02, -2.2053e-02, 1.2378e-02, -5.8264e-03),
    3: (18.159, -2.3127e-02, -1.9956e-03, -2.8064e-03, -3.9005e-02, 3.5874e-02, -1.0073e-02),
    4: (-23.895, -5.635e-02, 1.1552e-01, -9.8662e-02, 2.1842e-02, 2.8379e-02, -1.1922e-02),
    5: (19.982, -1.6186e-02, 6.9865e-02, -5.4074e-02, 2.7104e-02, -4.3518e-03, 2.567e-03),
    6: (-1.0, -1.2542e-01, -1.8111e-02, 6.3779e-03, 1.9466e-03, -2.505e-02, 1.6085e-02),
    7: (-1.0, -1.5408e-02, -7.5667e-02, 2.9074e-02, -6.0222e-03, -7.6631e-03, 3.4876e-03),
    8: (0.8913, 1.6058e-01, -1.436e-01, 1.2763e-01, -7.8736e-02, 2.6795e-02, -3.0103e-03),
    9: (1.5943, 8.5843e-02, -7.0767e-02, 4.5974e-02, -1.9302e-02, 5.1006e-03, -1.5507e-04),
    10: (-1.0, -5.8606e-02, 3.1859e-02, -1.6661e-02, 3.4636e-03, 1.8459e-05, -3.6905e-05),
    11: (-1.5232, 1.6776e-02, -1.8888e-03, 8.4907e-03, -4.2817e-03, 7.8711e-04, -5.3697e-05),
    12: (-1.0002, -2.6783e-02, 8.3666e-03, -7.9329e-04, 2.6178e-05, 5.609e-06, -5.9509e-07),
    13: (-12.579, -3.0225e-02, 5.3147e-03, -8.2935e-04, 7.8508e-05, -5.2473e-06, 2.5025e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9063271B2/embodiment-7")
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
