"""US10302908B2/embodiment-6: miniature camera lens, 6 elements, 2.869 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.869 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.35889, 0.788716, (1.59349, 67)),  # 1
    (6.43828, 0.731283, None),
    (10.09285, 0.886783, (1.55, 56.5)),
    (2.34867, 1.590543, None),
    (4.691, 4.19702, (1.632, 23.4)),  # 5
    (6.10157, 0.72414, None),
    (INF, 0.654121, None),  # 7: stop
    (-46.9581, 1.429055, (1.565, 58)),
    (-3.32137, 0.05, None),
    (7.6383, 3.316302, (1.565, 58)),  # 10
    (-3.59396, 0.098151, None),
    (-3.48229, 1.187266, (1.65, 21.4)),
    (-8.77036, 0.5, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 2.996603, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (2.392113, 8.98932e-04, 9.97497e-07, -3.78557e-07, -5.77969e-08),
    4: (-0.674649, -4.25914e-03, 2.31864e-04, 2.8045e-05, -3.21048e-06),
    5: (-3.600945, 8.70946e-04, 1.87036e-04, -1.44339e-05, 8.96235e-07),
    6: (9.859646, 3.87303e-03, 7.51924e-04, 6.00033e-06, 6.36217e-05),
    8: (48.834336, -1.72252e-03, -4.26183e-04, -1.86984e-05, 4.89675e-06),
    9: (0.598662, -1.22424e-03, -2.84805e-04, 2.0347e-05, -4.92982e-06),
    10: (-0.950557, -4.4367e-04, -2.35935e-05, -6.30611e-08, 1.2079e-07),
    11: (-0.210991, -6.67977e-04, 2.14176e-04, -3.96553e-06, 8.25297e-07),
    12: (-0.176816, 5.31156e-04, -8.00344e-05, 2.06508e-05, 8.26272e-07),
    13: (-18.771657, 1.81487e-03, -7.76859e-06, -1.60684e-05, 7.60731e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10302908B2/embodiment-6")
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
