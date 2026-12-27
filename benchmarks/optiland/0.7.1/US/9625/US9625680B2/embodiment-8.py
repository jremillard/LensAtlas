"""US9625680B2/embodiment-8: miniature camera lens, 5 elements, 2.37 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.37 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.004, None),  # 1: stop
    (3.36, 0.387, (1.544, 55.9)),
    (-3.869, 0.198, None),
    (-3.748, 0.5, (1.544, 55.9)),
    (-0.922, 0.106, None),  # 5
    (-0.505, 0.499, (1.514, 56.8)),
    (-0.953, 0.05, None),
    (-1.223, 0.28, (1.64, 23.3)),
    (-2.737, 0.03, None),
    (0.715, 0.587, (1.544, 55.9)),  # 10
    (1.031, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.415, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.0, -2.5796e-02, -2.6031e+00, 3.7523e+01, -3.3469e+02, 1.6361e+03, -4.1165e+03, 4.1099e+03),
    3: (-1.0, -3.5069e-01, 1.3861e+00, -1.7908e+01, 9.3098e+01, -2.9435e+02, 5.2508e+02, -4.158e+02),
    4: (1.0, -1.8004e-01, -2.1047e+00, 1.0948e+01, -5.4036e+01, 9.7716e+01, -6.1277e+01, 0.0),
    5: (-6.6043, 1.3607e-01, -3.9093e+00, 1.9805e+01, -5.9671e+01, 1.0148e+02, -9.2234e+01, 3.503e+01),
    6: (-3.8317, -2.7188e-01, -1.5655e-01, 1.7854e+00, 1.0566e+00, -7.6115e+00, 7.7394e+00, -2.4935e+00),
    7: (-1.0001, -3.0095e+00, 1.3922e+01, -3.6764e+01, 5.808e+01, -5.2281e+01, 2.4561e+01, -4.6391e+00),
    8: (-1.0, -3.2139e+00, 1.1955e+01, -2.4239e+01, 2.8723e+01, -1.9419e+01, 7.011e+00, -1.0534e+00),
    9: (-2.731, -1.1677e+00, 2.8317e+00, -3.8166e+00, 3.0748e+00, -1.4138e+00, 3.451e-01, -3.4095e-02),
    10: (-5.6022, 1.2484e-01, -1.6591e-01, 8.3754e-02, -2.4757e-02, 4.2822e-03, -3.7944e-04, 0.0),
    11: (-2.7967, 1.6562e-03, -4.761e-02, 2.5039e-02, -6.4793e-03, 8.5694e-04, -5.0125e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9625680B2/embodiment-8")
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
