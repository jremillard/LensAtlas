"""US12197040B2/embodiment-2: miniature camera lens, 8 elements, 6.81 mm, f/1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.81 / 1.78
HALF_FIELD = 38.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.8, None),  # 1: stop
    (2.6345, 1.106, (1.545, 56.1)),
    (14.073, 0.167, None),
    (10.7691, 0.347, (1.679, 18.4)),
    (5.2095, 0.528, None),  # 5
    (45.9634, 0.393, (1.686, 18.4)),
    (21.117, 0.165, None),
    (84.1607, 0.735, (1.544, 56)),
    (-15.3734, -0.278, None),
    (INF, 0.877, None),  # 10
    (6.9579, 0.462, (1.587, 28.3)),
    (29.0344, 0.582, None),
    (-10.1247, 0.598, (1.566, 37.4)),
    (-5.8813, 0.081, None),
    (-29.948, 0.52, (1.566, 37.4)),  # 15
    (2.8919, 0.15, None),
    (2.7112, 0.542, (1.614, 25.6)),
    (2.9066, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.423, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    2: (-0.82836, 5.83604e-03, 4.52357e-04, 1.25744e-04, -1.99633e-05, -9.20825e-06, 5.28382e-06, -9.91693e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-59.8364, -6.51134e-03, 4.41679e-03, -1.518e-03, 2.68963e-04, -2.15638e-05, -1.43045e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (21.6467, -1.67851e-02, 1.07722e-02, -3.36907e-03, 5.38397e-04, 5.33971e-05, -2.69576e-05, 3.38377e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (5.17091, -1.03066e-02, 7.11824e-03, -1.66481e-04, -2.24295e-03, 1.6804e-03, -5.37226e-04, 7.35326e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (89.3959, -2.57195e-02, 1.80643e-03, -5.08697e-03, 3.58493e-03, -1.8593e-03, 5.99991e-04, -7.27492e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (71.9573, -3.08055e-02, 9.69676e-03, -1.225e-02, 8.66258e-03, -4.39265e-03, 1.53202e-03, -2.83373e-04, 2.08712e-05, 0.0, 0.0, 0.0, 0.0),
    8: (-99.0, -2.24199e-02, 1.34775e-02, -1.26002e-02, 9.47853e-03, -5.9674e-03, 2.62653e-03, -6.8829e-04, 9.64784e-05, -5.59059e-06, 0.0, 0.0, 0.0),
    9: (41.1908, -2.49751e-02, 1.00083e-02, -8.11526e-03, 5.62918e-03, -2.56745e-03, 6.96508e-04, -1.03255e-04, 6.52621e-06, 0.0, 0.0, 0.0, 0.0),
    11: (-36.6014, -5.65007e-03, 7.77303e-03, -1.63805e-02, 1.13733e-02, -4.89645e-03, 1.33104e-03, -2.20562e-04, 2.00724e-05, -7.56867e-07, 0.0, 0.0, 0.0),
    12: (-98.9961, -3.70262e-03, 1.16327e-02, -1.58654e-02, 8.53174e-03, -2.86556e-03, 6.32398e-04, -8.98871e-05, 7.89963e-06, -3.91336e-07, 8.37832e-09, 0.0, 0.0),
    13: (-98.999, -1.60036e-02, 1.37315e-02, -1.18091e-02, 5.02195e-03, -1.30135e-03, 2.11992e-04, -2.13047e-05, 1.26361e-06, -3.99239e-08, 5.05229e-10, 0.0, 0.0),
    14: (-95.0995, -3.33531e-02, 2.07179e-02, -1.33851e-02, 5.36136e-03, -1.31299e-03, 2.01328e-04, -1.94091e-05, 1.14384e-06, -3.76995e-08, 5.33115e-10, 0.0, 0.0),
    15: (28.9749, -3.72663e-02, 7.80607e-03, -2.45384e-03, 7.51117e-04, -1.41486e-04, 1.69366e-05, -1.35551e-06, 7.33055e-08, -2.58785e-09, 5.39099e-11, -5.01735e-13, 0.0),
    16: (-33.6847, 8.19557e-03, -1.51813e-02, 8.47232e-03, -2.59332e-03, 4.77772e-04, -5.58557e-05, 4.24048e-06, -2.08217e-07, 6.37019e-09, -1.10194e-10, 8.21492e-13, 0.0),
    17: (-24.0285, 2.37059e-02, -3.3366e-02, 1.63155e-02, -4.41658e-03, 7.4443e-04, -8.25922e-05, 6.1959e-06, -3.16283e-07, 1.08282e-08, -2.37966e-10, 3.03418e-12, -1.70661e-14),
    18: (-0.789873, -3.48732e-02, -1.64154e-03, 2.65411e-03, -7.14966e-04, 1.04473e-04, -9.51135e-06, 5.6131e-07, -2.14627e-08, 5.12072e-10, -6.88091e-12, 3.83535e-14, 2.86391e-17),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12197040B2/embodiment-2")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
