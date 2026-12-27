"""US10627603B2/embodiment-6: miniature camera lens, 6 elements, 7.49 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.49 / 2.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.774, None),  # 1: stop
    (2.137, 0.786, (1.544, 55.9)),
    (5.489, 0.327, None),
    (18.877, 0.414, (1.544, 55.9)),
    (-6.265, 0.288, None),  # 5
    (-31.104, 0.22, (1.669, 19.5)),
    (4.384, 1.94, None),
    (16.578, 0.665, (1.65, 21.5)),
    (-26.935, 0.156, None),
    (49.744, 0.22, (1.534, 55.9)),  # 10
    (2.596, 0.35, None),
    (2.303, 0.346, (1.669, 19.5)),
    (2.755, 0.35, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 1.012, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.06349, -1.6453e-03, 1.2902e-03, 1.1372e-04, -3.1875e-05, 4.4192e-05, 0.0, 0.0),
    3: (-8.9813, 1.2658e-03, 7.779e-03, -1.3926e-03, 2.6493e-04, -8.9443e-05, 0.0, 0.0),
    4: (4.8279, -5.4437e-03, 1.6207e-02, -8.7291e-03, 2.0942e-03, -4.9877e-04, 8.3949e-05, 0.0),
    5: (-32.331, 1.6431e-02, -9.008e-03, 2.2109e-03, -8.3294e-04, 3.2274e-04, -3.8945e-05, 0.0),
    6: (-89.657, 2.9887e-02, -7.0123e-02, 7.1515e-02, -4.0006e-02, 1.302e-02, -2.0142e-03, 0.0),
    7: (-0.31584, 1.2071e-02, -3.9322e-02, 4.6274e-02, -1.8329e-02, 2.8713e-03, 0.0, 0.0),
    8: (90.0, -3.3051e-02, 8.964e-03, -1.0605e-02, 3.6016e-03, -7.1092e-04, 0.0, 0.0),
    9: (-47.778, -2.5931e-02, -3.3878e-02, 3.5537e-02, -1.9564e-02, 5.474e-03, -7.9429e-04, 5.0555e-05),
    10: (-90.0, -8.0791e-02, -8.3857e-02, 9.9618e-02, -4.6568e-02, 1.0617e-02, -1.0365e-03, 2.267e-05),
    11: (-9.2444, -9.1389e-02, 2.8831e-02, -7.6174e-03, 1.9115e-03, -4.0597e-04, 5.8258e-05, -3.7664e-06),
    12: (-4.4358, -1.5041e-01, 1.0248e-01, -5.1324e-02, 1.4357e-02, -2.2166e-03, 1.8133e-04, -6.2423e-06),
    13: (-10.087, -1.148e-01, 6.5741e-02, -2.7661e-02, 6.5049e-03, -7.9436e-04, 4.247e-05, -4.448e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627603B2/embodiment-6")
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
