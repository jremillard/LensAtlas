"""US11106012B2/embodiment-5: wide-angle lens, 6 elements, 1.99 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.99 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.836, 0.398, (1.6, 60)),  # 1
    (-2.317, 0.148, None),
    (1.561, 0.278, (1.653, 22.7)),
    (1.381, 0.349, None),
    (INF, 0.071, None),  # 5: stop
    (5.072, 0.637, (1.605, 43.7)),
    (-1.644, -0.07, None),
    (INF, 0.382, None),
    (-4.79, 0.28, (1.767, 17.7)),
    (5.514, 0.111, None),  # 10
    (-2.566, 0.84, (1.6, 60)),
    (-0.704, 0.03, None),
    (1.349, 0.35, (1.6, 60)),
    (0.635, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.453, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-21.482, 6.6175e-02, -4.9954e-03, -4.9673e-03, 2.5917e-03, -5.7106e-04, 4.5015e-05, 0.0),
    2: (-55.902, 6.6944e-02, 7.8617e-02, -8.4822e-02, 3.1727e-02, -5.5874e-03, 3.921e-04, 0.0),
    3: (0.13607, 4.9119e-02, -5.7873e-01, 3.0726e+00, -6.4079e+00, 5.8099e+00, -1.9846e+00, 0.0),
    4: (0.81099, -9.5955e-02, 1.606e-01, 5.1412e+00, -2.431e+01, 4.3825e+01, -2.668e+01, 0.0),
    6: (-42.853, 3.5967e-02, -2.6116e-01, 2.1296e+00, -1.2428e+01, 3.2325e+01, -3.2907e+01, 0.0),
    7: (-0.29508, -1.9165e-01, 2.4083e-01, -7.6696e-01, 1.1209e+00, -1.4061e+00, 4.5552e-01, 0.0),
    9: (13.107, -6.1539e-01, 3.1332e-01, 2.3062e+00, -7.9566e+00, 1.2953e+01, -1.1336e+01, 4.0177e+00),
    10: (-66.079, -4.1615e-01, 5.2004e-01, -2.7208e-01, -3.6612e-02, 1.7669e-01, -1.2803e-01, 3.0996e-02),
    11: (-10.821, 5.1781e-02, -1.4401e-01, 2.312e-01, -1.7934e-01, 9.3067e-02, -3.5239e-02, 5.9258e-03),
    12: (-4.0062, -4.6117e-01, 6.7457e-01, -6.3875e-01, 4.0498e-01, -1.3842e-01, 2.1087e-02, -8.894e-04),
    13: (-4.18, -2.7915e-01, 1.9011e-01, -8.4581e-02, 2.3332e-02, -3.7431e-03, 3.2044e-04, -1.1347e-05),
    14: (-4.0965, -1.702e-01, 9.5565e-02, -3.5007e-02, 7.7717e-03, -1.0148e-03, 7.0776e-05, -1.9879e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106012B2/embodiment-5")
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
