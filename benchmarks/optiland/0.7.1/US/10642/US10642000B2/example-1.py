"""US10642000B2/example-1: wide-angle lens, 6 elements, 2.315 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.315 / 2.28
HALF_FIELD = 59.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.55999, 0.435, (1.5439, 55.95)),  # 1
    (5.06448, 0.364, None),
    (-7.86308, 0.375, (1.5439, 55.95)),
    (-3.9709, -0.01, None),
    (INF, 0.081, None),  # 5: stop
    (-28.56217, 0.505, (1.5439, 55.95)),
    (-3.00781, 0.076, None),
    (3.08901, 0.27, (1.6448, 22.44)),
    (2.46578, 0.117, None),
    (-11.51651, 1.324, (1.5352, 56.12)),  # 10
    (-0.79018, 0.075, None),
    (2.50629, 0.546, (1.615, 25.92)),
    (0.71046, 0.69, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.438, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (195.34, 1.1703e-01, -3.0807e-02, -1.8026e-03, 1.3708e-02, -1.4536e-02, 6.7842e-03, -1.4794e-03),
    2: (20.751, 1.7303e-01, 7.1594e-02, -3.5572e-01, 5.0294e-01, -4.6825e-01, 1.0361e-01, 4.4635e-02),
    3: (13.912, 4.1401e-03, -6.7636e-02, 1.6852e-02, 7.1133e-02, 8.1643e-02, 8.014e-02, -2.1052e-01),
    4: (-33.195, -1.1068e-02, 4.1834e-02, -2.1737e-01, -2.3331e-01, 4.0562e+00, 1.6251e+01, -5.0783e+01),
    6: (0.0, -1.7979e-02, -2.4573e-01, 9.3526e-02, 2.5465e-01, -6.0456e-01, -9.9008e-01, 8.5028e+00),
    7: (6.6046, -6.0387e-01, 1.2562e+00, -2.6378e+00, 2.9638e+00, -1.4909e+00, 7.3614e-03, 2.8555e-01),
    8: (4.9923, -7.0608e-01, 1.0075e+00, -1.8175e+00, 2.1228e+00, -1.082e+00, 1.8807e-01, -7.1782e-02),
    9: (-13.321, -5.3607e-02, -1.6023e-01, 4.2929e-01, -5.3723e-01, 3.1692e-01, -6.8392e-02, -2.9793e-03),
    10: (36.519, 1.384e-01, -1.9504e-01, 3.1499e-01, -3.621e-01, 2.0636e-01, -4.3893e-02, 2.538e-04),
    11: (-1.932, 8.0324e-02, -2.8161e-01, 3.181e-01, -2.1616e-01, 8.4989e-02, -1.3626e-02, 3.1853e-04),
    12: (-47.58, -2.9274e-02, -1.8714e-01, 1.9924e-01, -1.1268e-01, 3.356e-02, -4.9177e-03, 3.2755e-04),
    13: (-4.2258, -1.0722e-01, 3.9764e-02, -6.9382e-03, -1.1952e-03, 7.6503e-04, -1.3206e-04, 8.1504e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10642000B2/example-1")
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
