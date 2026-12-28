"""US10641999B2/table-3: wide-angle lens, 6 elements, 1.57 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.57 / 2.4
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.39876, 0.351, (1.5352, 56.12)),  # 1
    (2.32065, 0.426, None),
    (-17.3006, 0.286, (1.6397, 23.53)),
    (-5.05831, 0.033, None),
    (INF, 0.07, None),  # 5: stop
    (4.26982, 0.422, (1.5439, 55.95)),
    (-1.18175, 0.167, None),
    (-1.38123, 0.235, (1.651, 21.51)),
    (34.21368, 0.039, None),
    (-11.4636, 0.587, (1.5439, 55.95)),  # 10
    (-0.50698, 0.045, None),
    (1.55734, 0.331, (1.5352, 56.12)),
    (0.44118, 0.6, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.238, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (23.361, 2.484e-01, -8.3927e-02, 1.3938e-02, 2.0131e-03, 0.0, 0.0, 0.0),
    2: (6.4521, 3.4014e-01, 2.2233e-01, -8.0855e-01, -2.6679e-02, 0.0, 0.0, 0.0),
    3: (0.0, -9.8391e-02, -7.3417e-01, 1.2017e+00, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -1.1027e-01, -6.9695e-01, 1.8289e+00, 0.0, 0.0, 0.0, 0.0),
    6: (-39.804, -2.8138e-01, -1.9034e+00, -1.2616e+00, 2.5095e+01, -1.8255e+02, -1.3876e+03, 8.811e+03),
    7: (1.9845, -2.9328e-01, -1.4982e+00, 2.0494e+00, 4.5224e+00, -1.9805e+01, -1.3739e+02, 4.5382e+02),
    8: (-0.70961, -3.8461e-01, -6.04e-01, 2.054e+00, 5.246e+00, 1.0188e+00, -1.6181e+01, -3.0798e+00),
    9: (0.0, -1.481e-01, 1.1124e-01, 1.2859e-02, 1.473e-01, 0.0, 0.0, 0.0),
    10: (0.0, 1.2312e-01, -1.1914e-01, -3.1505e-02, 2.4583e-01, 0.0, 0.0, 0.0),
    11: (-3.3504, -3.014e-01, 2.4149e-01, 1.8239e-01, 1.1863e-01, 7.8022e-02, 5.9354e-03, -1.5332e-01),
    12: (-3.8693, -2.6423e-01, -8.2691e-03, 1.8736e-02, 8.9028e-03, -2.8955e-04, -1.9826e-03, 2.5736e-03),
    13: (-4.325, -1.3635e-01, 3.5501e-02, -5.0654e-03, -8.9013e-04, -4.4172e-04, -1.4648e-05, 8.4076e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10641999B2/table-3")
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
