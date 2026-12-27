"""US11112580B2/embodiment-3: miniature camera lens, 8 elements, 6.46 mm, f/1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 6.46 / 1.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.844, None),  # 1
    (3.289, 1.234, (1.545, 56)),
    (25.399, 0.035, None),
    (7.442, 0.295, (1.655, 17.5)),
    (4.828, 0.223, None),  # 5
    (INF, 0.546, None),  # 6: stop
    (27.857, 0.288, (1.655, 17.5)),
    (14.018, 0.023, None),
    (INF, 0.098, None),
    (-185.687, 0.622, (1.544, 55.9)),  # 10
    (-8.492, 0.128, None),
    (-71.936, 0.4, (1.544, 55.9)),
    (100.0, 0.471, None),
    (15.527, 0.626, (1.55, 48.5)),
    (5.556, 0.072, None),  # 15
    (2.184, 0.557, (1.544, 55.9)),
    (5.536, 1.104, None),
    (43.17, 0.566, (1.534, 55.9)),
    (2.816, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),  # 20
    (INF, 0.357, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.035499, -1.3739e-03, 1.8512e-03, -1.3982e-03, 6.0076e-04, -1.4223e-04, 1.7758e-05, -9.4495e-07, 0.0, 0.0),
    3: (84.22, -1.4006e-02, 1.301e-02, -5.577e-03, 1.2543e-03, -1.47e-04, 7.1938e-06, 0.0, 0.0, 0.0),
    4: (-11.829, -2.1892e-02, 1.4881e-02, -5.2367e-03, 7.5242e-04, 7.7772e-06, -7.0072e-06, 0.0, 0.0, 0.0),
    5: (-5.2971, -1.0387e-02, 5.1849e-03, -3.4064e-03, 1.9551e-03, -7.0422e-04, 1.0431e-04, 0.0, 0.0, 0.0),
    7: (-70.704, -2.2644e-02, -7.1821e-03, 6.3214e-03, -4.1481e-03, 1.344e-03, -1.5447e-04, 0.0, 0.0, 0.0),
    8: (-1.7005, -1.3172e-02, -1.8067e-02, 1.7988e-02, -9.8263e-03, 2.6935e-03, -2.8856e-04, 3.6319e-06, 0.0, 0.0),
    10: (0.0, 1.36e-02, -3.6152e-02, 3.5594e-02, -1.8817e-02, 5.2419e-03, -7.0951e-04, 3.6943e-05, 0.0, 0.0),
    11: (11.553, 5.9928e-02, -9.3969e-02, 6.5826e-02, -2.6418e-02, 5.999e-03, -7.1854e-04, 3.6767e-05, 0.0, 0.0),
    12: (0.0, 8.3962e-02, -1.1012e-01, 6.5073e-02, -2.1898e-02, 3.8943e-03, -3.0933e-04, 5.9537e-06, 0.0, 0.0),
    13: (-90.0, 3.4499e-02, -4.274e-02, 1.8587e-02, -3.7023e-03, -5.5741e-05, 1.4562e-04, -2.1607e-05, 1.004e-06, 0.0),
    14: (0.0, 1.2613e-02, -1.1667e-02, 1.415e-03, 7.5484e-04, -3.6001e-04, 6.4517e-05, -5.9144e-06, 2.4121e-07, 0.0),
    15: (-14.183, -5.9007e-02, 2.1006e-02, -6.7581e-03, 9.6601e-04, 1.6745e-04, -9.4777e-05, 1.6132e-05, -1.2546e-06, 3.7669e-08),
    16: (-1.0, -5.2477e-02, 1.436e-02, -7.3962e-03, 2.106e-03, -3.6061e-04, 3.6224e-05, -1.8511e-06, 3.0798e-08, 3.7561e-10),
    17: (0.0, 3.4483e-02, -2.2729e-02, 5.5508e-03, -8.8198e-04, 9.6051e-05, -6.9966e-06, 3.1937e-07, -7.9928e-09, 7.9227e-11),
    18: (0.0, -6.8533e-02, 8.5322e-03, 5.9449e-04, -2.6426e-04, 3.2119e-05, -2.1049e-06, 8.0089e-08, -1.6694e-09, 1.4793e-11),
    19: (-0.8093, -6.8066e-02, 1.3917e-02, -2.2089e-03, 2.394e-04, -1.6918e-05, 7.6339e-07, -2.1198e-08, 3.3113e-10, -2.2448e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14, 7: 16, 8: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11112580B2/embodiment-3")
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
