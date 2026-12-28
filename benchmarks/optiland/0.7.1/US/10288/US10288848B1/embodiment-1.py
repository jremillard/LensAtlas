"""US10288848B1/embodiment-1: miniature camera lens, 7 elements, 3.66 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.66 / 2.25
HALF_FIELD = 39.61

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (1.609, 0.2, (1.6713, 19.24)),
    (1.289, 0.121, None),
    (2.476, 0.645, (1.5445, 55.99)),
    (-15.854, 0.03, None),  # 5
    (2.372, 0.2, (1.8052, 25.46)),
    (2.241, 0.393, None),
    (6.941, 0.624, (1.6713, 19.24)),
    (3.75, 0.283, None),
    (-6.997, 0.908, (1.7292, 54.67)),  # 10
    (-1.078, 0.02, None),
    (125.121, 0.2, (1.5388, 56.07)),
    (9.645, 0.269, None),
    (17.874, 0.252, (1.5388, 56.07)),
    (1.041, 0.704, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.6978, -6.161e-02, -1.2721e-02, 2.2799e-01, -3.6501e-01, -7.6069e-02, 5.605e-01, -3.3894e-01),
    3: (-4.1763, -7.4328e-02, 7.4877e-02, 2.9473e-02, -1.5199e-01, 4.6216e-03, 1.0501e-01, -7.61e-02),
    4: (-17.976, 2.958e-02, -3.7187e-02, -1.2148e-02, 1.6083e-01, -1.5462e-01, -2.1948e-01, 1.8566e-01),
    5: (-56.874, -4.7252e-02, -1.0709e-01, 8.3854e-02, 8.0718e-02, -1.2449e-01, -1.8357e-01, 2.031e-01),
    6: (0.0, -3.7971e-02, -1.101e-01, 8.0234e-02, 3.8788e-02, -8.2539e-02, -7.7032e-02, 8.113e-02),
    7: (0.0, -6.2496e-02, -4.8037e-02, 3.0089e-02, 2.4635e-02, -1.1624e-02, -3.5779e-02, 1.5481e-02),
    8: (-131.57, -1.0822e-01, -2.9447e-02, -2.9614e-02, 4.2919e-02, 4.7401e-02, -8.5857e-03, -2.2964e-02),
    9: (4.9173, -9.0215e-02, -1.6096e-04, 1.8987e-03, 7.0852e-04, 2.094e-03, -1.0272e-03, -1.7312e-04),
    10: (1.6158, 1.0855e-02, 2.3662e-02, -8.9087e-03, -2.8229e-04, 8.8645e-04, 1.8129e-05, -8.4595e-05),
    11: (-3.687, -6.8206e-02, 3.0562e-02, -7.3639e-04, -3.7437e-04, -7.4097e-05, -1.5555e-05, 8.1501e-06),
    12: (112.97, -1.1334e-02, -1.5473e-03, -4.0134e-04, -2.1496e-04, 3.2132e-05, 1.1374e-05, 1.4862e-06),
    13: (-1.3078, 4.7958e-04, 3.7171e-04, -2.5067e-05, 1.1602e-06, 4.4256e-07, -1.3384e-07, -6.7425e-08),
    14: (0.091454, 1.4639e-03, -5.6727e-04, 5.5793e-05, 1.0616e-05, 3.1963e-07, -2.0088e-07, -4.5747e-08),
    15: (-6.1571, -2.0941e-02, 2.9095e-03, -3.2004e-04, 4.726e-06, 1.1272e-06, 1.6534e-07, -3.2801e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10288848B1/embodiment-1")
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
