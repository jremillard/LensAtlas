"""US9958643B2/embodiment-5: miniature camera lens, 4 elements, 1.329 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.329 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.764838324, 0.175, (1.584, 29.88)),  # 1
    (0.729251375, 0.105, None),
    (INF, 0.05, None),  # 3: stop
    (0.770395463, 0.297, (1.545, 55.96)),
    (-3.142770862, 0.142, None),  # 5
    (-0.364018853, 0.175, (1.642, 22.46)),
    (-0.411367225, 0.05, None),
    (0.704534047, 0.175, (1.642, 22.46)),
    (0.566378176, 0.133, None),
    (INF, 0.21, (1.517, 64.13)),  # 10
    (INF, 0.426, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-15.56135, 4.702703e+00, -1.160799e+02, 2.832783e+03, -4.795248e+04, 5.01752e+05, -3.109684e+06, 1.043435e+07, -1.459442e+07, 1.874596e+01),
    2: (-32.80664, 7.815202e+00, -1.393947e+02, 2.293905e+02, 4.713187e+04, -1.090364e+06, 1.139193e+07, -5.906522e+07, 1.229646e+08, 0.0),
    4: (-0.3827055, -7.484692e-01, -3.722463e+01, 1.632621e+03, -5.067966e+04, 8.450075e+05, -8.139072e+06, 4.116555e+07, -8.582584e+07, 0.0),
    5: (-26.44155, -1.194821e+00, -5.746811e+01, 1.097333e+03, -2.273134e+04, 2.609284e+05, -1.526369e+06, 4.236962e+06, -4.104192e+06, 0.0),
    6: (-0.9330802, 2.840791e-01, 2.103726e+01, -1.663331e+03, 3.161881e+04, -2.054994e+05, 2.733846e+05, 2.190178e+06, -6.82218e+06, 0.0),
    7: (-1.025218, -4.611834e+00, 1.376837e+02, -1.900876e+03, 1.231873e+04, 2.342849e+04, -6.727018e+05, 2.990921e+06, -4.349295e+06, 0.0),
    8: (-36.02467, -2.350703e+00, 1.381331e+01, -2.230149e+02, 1.983758e+03, -7.402581e+03, -2.462934e+03, 9.002743e+04, -1.771508e+05, 0.0),
    9: (-10.30472, -2.912683e+00, 1.830157e+01, -1.401876e+02, 7.950709e+02, -2.878355e+03, 6.062118e+03, -6.575243e+03, 2.609779e+03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9958643B2/embodiment-5")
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
