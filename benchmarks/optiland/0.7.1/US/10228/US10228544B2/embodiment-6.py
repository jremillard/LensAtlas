"""US10228544B2/embodiment-6: miniature camera lens, 8 elements, 1.799 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.799 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-170.7343334, 7.52, (1.497, 81.61)),  # 1
    (17.34995131, 24.324, None),
    (-104.8524943, 4.721, (1.639, 44.87)),
    (14.9061928, 8.049, None),
    (-97.02023992, 39.313, (2.003, 19.32)),  # 5
    (-28.30030412, 3.445, None),
    (8.679254083, 3.407, (1.661, 20.4)),
    (5.386046204, 4.344, None),
    (INF, 1.077, None),  # 9: stop
    (11.110907, 4.815, (1.497, 81.61)),  # 10
    (-8.52093511, 2.625, None),
    (-8.013128971, 1.169, (1.661, 20.4)),
    (31.37125086, 0.635, None),
    (-29.64872917, 2.585, (1.497, 81.61)),
    (-7.033031619, 0.05, None),  # 15
    (12.07947786, 9.318, (2.001, 29.13)),
    (-46.69900375, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.699, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (7.894033, 5.333454e-06, -4.758083e-10, -1.886676e-13, 8.296853e-17),
    2: (-0.3788562, -2.409881e-05, -9.02718e-09, 1.008199e-10, -4.059811e-14),
    3: (-3.184856, 1.244563e-06, 1.634623e-09, 2.950062e-12, -4.650102e-15),
    4: (-0.04861005, -2.256919e-05, -3.372145e-08, -5.846059e-11, -7.696123e-13),
    5: (-1.069175, 3.809418e-06, 6.302888e-09, 3.309783e-11, 4.639312e-14),
    6: (-1.001094, 1.419848e-05, 2.403291e-07, -1.8475e-09, 3.686305e-12),
    7: (0.009189787, -2.049173e-04, -8.242483e-07, 1.188838e-07, -9.588679e-10),
    8: (-0.002202689, -5.69496e-04, -1.082842e-05, 7.326892e-07, -9.465156e-09),
    10: (-0.3497016, -6.366809e-05, 1.149904e-08, -2.331187e-07, 3.430276e-09),
    11: (0.05036818, 2.750097e-04, -1.082315e-05, 1.549108e-07, -4.367885e-11),
    12: (0.1253105, 2.645454e-05, -9.837898e-07, 8.155852e-07, -1.109404e-08),
    13: (-15.712, -1.862266e-04, 4.565016e-06, 6.791231e-07, -1.597944e-08),
    14: (-50.0, 2.590479e-04, 7.567558e-06, 4.329546e-07, -1.202629e-08),
    15: (-0.8998607, 2.816869e-04, 1.077331e-05, 1.822003e-07, -1.214532e-09),
    16: (-0.1430685, -4.51653e-05, 6.08624e-07, 8.957219e-09, -4.083764e-11),
    17: (-46.22954, 6.882074e-05, 3.668719e-07, 2.128179e-08, 8.566527e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10228544B2/embodiment-6")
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
