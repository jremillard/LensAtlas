"""US12669682B2/embodiment-2: camera lens, 6 elements, 11.9 mm, f/1.89. Optiland 0.7.1.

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
EPD = 11.9 / 1.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.564, None),  # 1: stop
    (3.8087, 2.2, (1.544, 56)),
    (-40.0, 0.059, None),
    (6.3003, 0.5, (1.639, 23.5)),
    (2.5942, 0.62, None),  # 5
    (7.4842, 0.651, (1.562, 44.6)),
    (11.7356, 0.109, None),
    (INF, 0.62, None),
    (-12.7706, 0.513, (1.66, 20.4)),
    (-9.8039, -0.551, None),  # 10
    (INF, 1.239, None),
    (-1.4717, 0.356, (1.587, 28.3)),
    (-1.8118, 0.074, None),
    (3.6, 0.76, (1.587, 28.3)),
    (4.6122, 0.314, None),  # 15
    (INF, 4.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.026, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    2: (-0.255637, 4.61301885e-04, 1.42430027e-04, -9.45741875e-05, 4.2019772e-05, -1.0470213e-05, 1.45009837e-06, -9.04742044e-08, -1.57268265e-09, 5.3068458e-10, -2.12324458e-11, 0.0, 0.0),
    3: (-99.0, 5.42893473e-03, 2.80774075e-03, -5.17100378e-03, 3.62638136e-03, -1.60951822e-03, 4.88827717e-04, -1.03631238e-04, 1.53123266e-05, -1.54519743e-06, 1.01498329e-07, -3.91028867e-09, 6.70204113e-11),
    4: (0.198664, -1.73527945e-02, 9.46285081e-03, -7.33888628e-03, 3.94777744e-03, -1.47792529e-03, 3.83069185e-04, -6.69536889e-05, 7.48093485e-06, -4.66311698e-07, 8.02370766e-09, 7.27721285e-10, -3.36034544e-11),
    5: (-0.0595834, -3.04084824e-02, 8.65771523e-03, -4.14438102e-03, 1.75071814e-03, -9.06161822e-04, 4.61325685e-04, -1.75814576e-04, 4.43773367e-05, -6.96885376e-06, 6.17147008e-07, -2.35261639e-08, 0.0),
    6: (1.91515, -7.66570103e-03, -6.62911326e-06, 6.71409044e-05, 7.31395523e-04, -9.28210061e-04, 5.65614421e-04, -2.08244804e-04, 4.82820479e-05, -6.9264606e-06, 5.67169192e-07, -2.04198644e-08, 0.0),
    7: (-7.64128, -1.11020271e-02, 2.6919966e-03, -4.32737253e-03, 4.54775856e-03, -2.8387685e-03, 1.1299588e-03, -2.90635409e-04, 4.66168198e-05, -4.21702123e-06, 1.63413108e-07, 0.0, 0.0),
    9: (-64.3672, -1.55640755e-02, -3.28764803e-03, 3.56935631e-03, -2.48413403e-03, 1.26682209e-03, -4.46465151e-04, 9.45680007e-05, -1.06763469e-05, 4.96258115e-07, 0.0, 0.0, 0.0),
    10: (-76.7524, -1.78968045e-02, -2.87845182e-03, 5.1209166e-03, -3.85667571e-03, 1.72464473e-03, -3.59280639e-04, -4.79541196e-05, 4.67393784e-05, -1.11170242e-05, 1.20435734e-06, -5.10903313e-08, 0.0),
    12: (-1.06898, 1.09679632e-01, -1.27272903e-01, 1.21866207e-01, -9.10913276e-02, 5.24195057e-02, -2.24829426e-02, 7.00525124e-03, -1.55348564e-03, 2.39080384e-04, -2.44150729e-05, 1.50155497e-06, -4.2542487e-08),
    13: (-1.05309, 3.7374924e-02, -4.4359675e-02, 5.08560411e-02, -4.25102603e-02, 2.60730116e-02, -1.14246611e-02, 3.52341394e-03, -7.52521776e-04, 1.08379271e-04, -1.00151816e-05, 5.35425773e-07, -1.25826638e-08),
    14: (0.0331464, -8.60291893e-02, 4.28258749e-02, -2.08374868e-02, 8.01911003e-03, -2.34687905e-03, 5.1121089e-04, -8.13593184e-05, 9.27231752e-06, -7.35198519e-07, 3.85463281e-08, -1.20453407e-09, 1.70460574e-11),
    15: (-0.325159, -4.74766378e-02, 1.55862882e-02, -5.90554437e-03, 1.99399846e-03, -5.56888783e-04, 1.21848425e-04, -2.0088838e-05, 2.41593398e-06, -2.04030231e-07, 1.14056599e-08, -3.7746602e-10, 5.58200048e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12669682B2/embodiment-2")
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
