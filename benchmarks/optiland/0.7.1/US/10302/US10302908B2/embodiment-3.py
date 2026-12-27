"""US10302908B2/embodiment-3: miniature camera lens, 6 elements, 1.836 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.836 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (109.674, 2.215624, (1.59349, 67)),  # 1
    (11.90514, 2.286934, None),
    (26.79915, 2.056548, (1.565, 58)),
    (4.45011, 7.435645, None),
    (6.92547, 6.507416, (1.65, 21.4)),  # 5
    (5.51296, 0.590407, None),
    (INF, 0.439578, None),  # 7: stop
    (-14.7382, 1.186221, (1.565, 58)),
    (-3.47435, 0.550702, None),
    (8.40411, 2.900086, (1.565, 58)),  # 10
    (-3.14015, 1.770831, None),
    (-2.59697, 0.691679, (1.65, 21.4)),
    (-3.83947, 0.5, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 0.018333, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.207821, 3.81617e-04, -1.37985e-06, -1.60846e-08, 7.46842e-11),
    4: (-0.659944, -5.14797e-04, 2.77561e-05, -3.10192e-07, -6.42161e-09),
    5: (-7.079241, 2.79872e-03, -4.96109e-05, 1.71448e-06, 2.98519e-09),
    6: (-5.593145, 1.79754e-02, 4.99762e-03, -2.26081e-03, 9.34684e-04),
    8: (-11.775969, -3.48587e-03, -1.33176e-03, 8.57209e-04, -2.57339e-04),
    9: (1.641574, 1.85449e-03, -3.61185e-04, 1.08129e-04, -1.4603e-05),
    10: (1.094279, 1.18729e-03, -4.18982e-05, 6.44869e-06, -2.29714e-07),
    11: (-2.137734, 7.03991e-04, 5.37508e-05, 9.62408e-06, 3.40943e-07),
    12: (-0.55851, 2.28505e-04, 2.19497e-04, 1.9247e-05, 9.49907e-07),
    13: (-2.139927, 4.58047e-04, -4.31906e-05, 1.28326e-06, 7.72286e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10302908B2/embodiment-3")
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
