"""US12669682B2/embodiment-7: camera lens, 6 elements, 11.95 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 10000.0
STOP = 1
EPD = 11.95 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.189, None),  # 1: stop
    (4.2786, 2.123, (1.609, 56.7)),
    (-6.1167, 0.05, None),
    (-47.619, 0.397, (1.566, 37.4)),
    (3.0232, 0.634, None),  # 5
    (28.4188, 0.406, (1.562, 44.6)),
    (15.6769, 0.613, None),
    (32.5492, 0.774, (1.587, 28.3)),
    (-11.7951, -0.4, None),
    (INF, 0.872, None),  # 10
    (-1.8488, 0.32, (1.66, 20.4)),
    (-2.6604, 0.456, None),
    (3.879, 0.76, (1.566, 37.4)),
    (6.0318, 5.154, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.532, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    2: (-0.256381, -1.74117784e-04, 7.85585003e-05, -4.95733919e-05, 7.86221213e-06, 4.55450953e-08, -2.35886247e-07, 3.64246425e-08, -2.3816924e-09, 5.76350369e-11, 0.0, 0.0, 0.0),
    3: (-48.0332, -6.8982495e-03, 3.78668175e-03, -7.83703623e-04, 6.16184346e-05, 4.91736527e-06, -1.65593756e-06, 1.67346237e-07, -8.11944197e-09, 1.59859569e-10, 0.0, 0.0, 0.0),
    4: (-99.0, -1.52966348e-02, 9.82451649e-04, 4.65678276e-03, -3.07369353e-03, 1.10452474e-03, -2.69091181e-04, 4.70126029e-05, -5.92181061e-06, 5.24871269e-07, -3.09696743e-08, 1.08808601e-09, -1.71623497e-11),
    5: (-0.0584478, -3.66810804e-02, 6.14006631e-03, -7.46907382e-04, -1.57041879e-04, 1.44060529e-04, -7.8574336e-05, 2.54460861e-05, -4.74305939e-06, 5.10042728e-07, -2.97463522e-08, 7.34248934e-10, 0.0),
    6: (85.9057, 1.11362165e-02, -1.58736657e-02, 5.50138072e-03, -1.47143692e-03, 8.39167843e-04, -4.44784728e-04, 1.412839e-04, -2.69786652e-05, 3.09168489e-06, -1.97402197e-07, 5.4216654e-09, 0.0),
    7: (17.8303, -8.10540915e-04, -1.15500146e-02, 3.38695551e-03, 6.16148038e-04, -5.17955441e-04, 1.22961658e-04, -1.39929353e-05, 5.82448604e-07, 1.66571481e-08, -1.32002173e-09, 0.0, 0.0),
    8: (98.6735, -1.56101191e-02, -1.59624081e-03, -3.44622917e-03, 3.56098196e-03, -1.39292259e-03, 2.87581485e-04, -3.33982936e-05, 2.09434978e-06, -5.62569232e-08, 0.0, 0.0, 0.0),
    9: (-99.0, -4.48157491e-03, -1.55553096e-02, 2.3704845e-02, -2.75834818e-02, 2.05129536e-02, -9.70450982e-03, 2.98600296e-03, -5.96950351e-04, 7.48244514e-05, -5.34148977e-06, 1.65646531e-07, 0.0),
    11: (-1.10653, 7.31686641e-02, -8.28689299e-02, 1.10069556e-01, -1.14375776e-01, 8.30806293e-02, -4.14160683e-02, 1.4243845e-02, -3.37587966e-03, 5.41702563e-04, -5.62498765e-05, 3.41493602e-06, -9.21839367e-08),
    12: (-0.90994, 2.45912783e-02, -3.62192302e-02, 5.66318737e-02, -5.66616069e-02, 3.80209327e-02, -1.73647561e-02, 5.46227938e-03, -1.18326796e-03, 1.73384434e-04, -1.64163763e-05, 9.06707483e-07, -2.21938205e-08),
    13: (0.0145, -5.8304103e-02, 1.47290855e-02, -2.67463836e-03, -4.15127995e-04, 5.37560296e-04, -2.12335953e-04, 5.05424992e-05, -7.94753036e-06, 8.31935886e-07, -5.58668076e-08, 2.17951979e-09, -3.75606641e-11),
    14: (0.410006, -2.66362394e-02, 1.42022133e-03, 1.60813633e-03, -1.07816105e-03, 3.89194058e-04, -9.33313509e-05, 1.55080676e-05, -1.79021881e-06, 1.40422552e-07, -7.10007772e-09, 2.07009587e-10, -2.61038091e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12669682B2/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
