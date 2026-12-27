"""US11287616B2/embodiment-1: miniature camera lens, 7 elements, 5.52 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.52 / 1.6
HALF_FIELD = 39.345

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.732, None),  # 1: stop
    (2.382, 1.016, (1.5444, 55.82)),
    (17.437, 0.117, None),
    (9.618, 0.287, (1.67, 19.39)),
    (3.941, 0.539, None),  # 5
    (9.682, 0.349, (1.67, 19.39)),
    (8.897, 0.263, None),
    (-66.934, 0.598, (1.5444, 55.82)),
    (-9.612, 0.39, None),
    (17.315, 0.38, (1.5661, 37.71)),  # 10
    (8.667, 0.217, None),
    (2.302, 0.46, (1.5444, 55.82)),
    (8.088, 0.725, None),
    (-23.921, 0.448, (1.5346, 55.69)),
    (2.445, 0.378, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.391, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.022709, 7.2594e-04, -2.4188e-05, 1.1787e-03, -1.9502e-03, 1.7093e-03, -8.6723e-04, 2.5498e-04, -4.0964e-05, 2.6692e-06),
    3: (4.908, -2.2166e-02, 2.9343e-02, -2.6344e-02, 1.9411e-02, -1.1455e-02, 4.8864e-03, -1.3821e-03, 2.3025e-04, -1.7036e-05),
    4: (5.1519, -4.3828e-02, 5.2306e-02, -3.4785e-02, 1.569e-02, -4.3062e-03, 5.2431e-04, 4.4459e-05, -1.1152e-05, -4.8632e-07),
    5: (-0.22257, -2.6993e-02, 3.9025e-02, -2.3005e-02, 4.0542e-03, 1.0078e-02, -1.2283e-02, 6.9003e-03, -1.9958e-03, 2.4346e-04),
    6: (-2.5975, -3.4985e-02, -2.0464e-02, 3.6908e-02, -4.4445e-02, 2.9872e-02, -1.2074e-02, 2.7314e-03, -3.1997e-04, 2.4466e-05),
    7: (-5.0102, -2.4969e-02, -2.4311e-02, 3.1757e-02, -2.8884e-02, 1.7008e-02, -6.9362e-03, 1.9416e-03, -3.3211e-04, 2.7034e-05),
    8: (-27.862, -1.2667e-04, -2.7387e-02, 1.6616e-02, -2.0146e-03, -3.3739e-03, 2.3747e-03, -6.9243e-04, 9.6997e-05, -5.3807e-06),
    9: (10.119, 6.5495e-03, -3.0399e-02, 1.3617e-02, -4.144e-03, 1.3699e-03, -3.5094e-04, 4.9811e-05, -2.1303e-06, -1.3062e-07),
    10: (18.569, 8.0212e-04, 7.5514e-03, -1.1214e-02, 4.6698e-03, -1.4662e-03, 4.1418e-04, -8.1414e-05, 8.6389e-06, -3.6403e-07),
    11: (8.2033, -1.0426e-01, 6.8503e-02, -2.8021e-02, 5.5269e-03, -2.8518e-04, -7.713e-05, 1.4998e-05, -1.032e-06, 2.5436e-08),
    12: (-4.2509, -6.5911e-03, -7.1882e-03, -2.3216e-03, 1.3632e-03, -2.5947e-04, 2.6988e-05, -1.6491e-06, 5.5111e-08, -7.5862e-10),
    13: (-0.70699, 9.348e-02, -6.3104e-02, 1.9781e-02, -3.9545e-03, 5.3624e-04, -4.9604e-05, 3.0124e-06, -1.0867e-07, 1.771e-09),
    14: (-24.129, -7.2804e-02, 2.8231e-02, -5.8218e-03, 7.6088e-04, -6.5182e-05, 3.6611e-06, -1.3034e-07, 2.6774e-09, -2.4248e-11),
    15: (-9.4266, -4.5929e-02, 1.4832e-02, -3.4181e-03, 4.9666e-04, -4.5738e-05, 2.7306e-06, -1.0389e-07, 2.3094e-09, -2.2909e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11287616B2/embodiment-1")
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
