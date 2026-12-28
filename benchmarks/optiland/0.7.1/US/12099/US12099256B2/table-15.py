"""US12099256B2/table-15: miniature camera lens, 7 elements, 4.25 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 566.0
STOP = 1
EPD = 4.25 / 1.85
HALF_FIELD = 42.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.279, None),  # 1: stop
    (2.264, 0.473, (1.544, 56.114)),
    (5.387, 0.214, None),
    (10.867, 0.516, (1.535, 55.79)),
    (-6.274, 0.09, None),  # 5
    (-6.128, 0.232, (1.671, 20.39)),
    (-10.126, 0.219, None),
    (12.781, 0.379, (1.671, 20.39)),
    (4.989, 0.323, None),
    (-15.881, 1.0, (1.585, 30.62)),  # 10
    (-1.738, 0.083, None),
    (-5.539, 0.465, (1.667, 20.74)),
    (17.701, 0.268, None),
    (1.807, 0.517, (1.534, 55.77)),
    (1.04, 0.534, None),  # 15
    (INF, 0.297, (1.517, 64.167)),
    (INF, 0.298, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.46362, -3.7612e-03, -2.4704e-02, 2.1672e-01, -8.2779e-01, 1.6905e+00, -2.0128e+00, 1.397e+00, -5.2491e-01, 8.2536e-02),
    3: (17.837, -1.2876e-02, -1.0205e-01, 4.8857e-01, -1.4159e+00, 2.5234e+00, -2.8088e+00, 1.8892e+00, -7.0115e-01, 1.0994e-01),
    4: (70.675, -2.796e-02, 1.535e-03, 8.8199e-02, -3.9944e-01, 8.6097e-01, -1.0393e+00, 7.1596e-01, -2.6361e-01, 4.0605e-02),
    5: (7.1502, -2.1138e-02, -1.4978e-01, 7.6861e-01, -2.2149e+00, 3.885e+00, -4.2161e+00, 2.7629e+00, -1.0024e+00, 1.5487e-01),
    6: (-0.063777, 1.121e-03, -3.2111e-02, 2.8456e-01, -1.1058e+00, 2.2841e+00, -2.7067e+00, 1.8509e+00, -6.7988e-01, 1.0392e-01),
    7: (0.2604, -2.3648e-03, -1.6366e-03, 1.2351e-01, -5.4384e-01, 1.0913e+00, -1.2064e+00, 7.5867e-01, -2.548e-01, 3.5545e-02),
    8: (89.113, -7.7492e-02, -4.3249e-02, 2.7455e-01, -7.538e-01, 1.1182e+00, -9.7123e-01, 4.9032e-01, -1.3207e-01, 1.4556e-02),
    9: (2.7521, -9.4832e-02, 1.4911e-01, -2.3008e-01, 2.3891e-01, -1.671e-01, 7.7894e-02, -2.3424e-02, 4.0821e-03, -2.9368e-04),
    10: (33.702, -8.336e-02, 7.71e-02, 6.5333e-02, -2.359e-01, 2.7787e-01, -1.8359e-01, 7.1963e-02, -1.5742e-02, 1.486e-03),
    11: (-3.407, -8.0711e-02, 1.5398e-01, -1.8541e-01, 1.3389e-01, -6.2968e-02, 1.9817e-02, -3.9499e-03, 4.3524e-04, -1.9239e-05),
    12: (-12.251, 1.2131e-01, -2.9677e-02, -5.929e-02, 5.6557e-02, -2.6798e-02, 7.9746e-03, -1.505e-03, 1.6421e-04, -7.8415e-06),
    13: (14.528, 1.5031e-01, -1.1024e-01, 3.9271e-02, -8.6773e-03, 1.206e-03, -1.0583e-04, 6.0787e-06, -2.4376e-07, 5.7863e-09),
    14: (-10.19, -6.0268e-02, 1.948e-03, 5.2434e-03, -2.0053e-03, 3.5232e-04, -2.9696e-05, 7.5925e-07, 4.1193e-08, -2.1488e-09),
    15: (-4.2237, -5.8135e-02, 1.53e-02, -1.8964e-03, -5.6938e-04, 2.7551e-04, -4.7604e-05, 4.1965e-06, -1.8823e-07, 3.4081e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12099256B2/table-15")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(ROWS, EPD, HALF_FIELD))
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
