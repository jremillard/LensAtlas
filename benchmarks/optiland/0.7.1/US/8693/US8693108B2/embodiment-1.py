"""US8693108B2/embodiment-1: miniature camera lens, 5 elements, 3.05 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.05 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.167, None),  # 1: stop
    (1.38, 0.546, (1.544, 55.9)),
    (12.848, 0.286, None),
    (-1.297, 0.24, (1.64, 23.3)),
    (-2.162, 0.084, None),  # 5
    (4.544, 0.288, (1.544, 55.9)),
    (-11.174, 0.332, None),
    (-1.097, 0.431, (1.544, 55.9)),
    (-0.613, 0.05, None),
    (2.704, 0.34, (1.535, 56.3)),  # 10
    (0.647, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.574, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.5581, 2.1067e-02, 2.9801e-01, -1.4966e+00, 3.2824e+00, -3.9033e+00, 1.3267e+00),
    3: (-1.0, -1.1436e-01, -2.8108e-01, 2.9404e-01, -1.4515e+00, 2.2487e+00, -1.1185e+00),
    4: (-0.82427, 5.6892e-03, -4.6768e-02, -1.6276e-01, 4.7369e-01, 7.0419e-01, -7.7139e-01),
    5: (-6.7383, -9.4431e-02, 5.2893e-01, -6.9849e-01, -8.0922e-02, 1.7227e+00, -1.2315e+00),
    6: (-62.245, -1.9839e-01, 4.8043e-01, -1.8548e+00, 4.4602e+00, -7.1276e+00, 4.1872e+00),
    7: (3.0784, -1.2848e-01, -3.6178e-01, 1.2863e+00, -1.8517e+00, 8.8016e-01, 6.6497e-02),
    8: (-0.9781, -4.7791e-03, -3.9352e-01, 5.1041e-01, 9.5223e-01, -1.4846e+00, 5.2086e-01),
    9: (-3.785, -3.801e-01, 5.6431e-01, -9.592e-01, 1.3929e+00, -9.0378e-01, 2.0452e-01),
    10: (-51.581, -1.4061e-01, -2.9689e-02, 9.4657e-02, -8.6722e-02, 3.4881e-02, -4.9295e-03),
    11: (-6.4445, -1.8372e-01, 1.2977e-01, -8.3267e-02, 3.2467e-02, -7.1878e-03, 6.6487e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8693108B2/embodiment-1")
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
