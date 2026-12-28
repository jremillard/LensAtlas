"""US11262536B2/table-13: miniature camera lens, 6 elements, 4.786 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.786 / 1.75
HALF_FIELD = 39.49

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.475, None),  # 1: stop
    (2.071, 0.729, (1.5444, 55.82)),
    (5.745, 0.073, None),
    (1.88, 0.172, (1.67, 19.39)),
    (1.7, 0.567, None),  # 5
    (-18.271, 0.722, (1.5444, 55.82)),
    (-2.086, 0.141, None),
    (-1.954, 0.26, (1.6449, 22.54)),
    (-9.327, 0.453, None),
    (3.575, 0.708, (1.64, 23.54)),  # 10
    (-77.8, 0.685, None),
    (-10.8, 0.477, (1.5444, 55.82)),
    (2.799, 0.338, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.297, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.266759, 1.10228e-03, 2.74031e-02, -5.8115e-02, 7.40361e-02, -5.87719e-02, 2.91357e-02, -8.77425e-03, 1.51884e-03, -1.32326e-04),
    3: (-126.921, -1.82346e-02, 7.82181e-02, -1.98747e-01, 3.41703e-01, -3.81075e-01, 2.67392e-01, -1.13437e-01, 2.65169e-02, -2.63017e-03),
    4: (0.899357, -1.59106e-01, 1.23792e-01, -3.40958e-01, 7.68657e-01, -1.10653e+00, 9.79443e-01, -5.24714e-01, 1.57252e-01, -2.0534e-02),
    5: (0.733756, -8.83832e-02, 2.68292e-02, -2.44195e-01, 7.55541e-01, -1.2273e+00, 1.15348e+00, -6.36701e-01, 1.92006e-01, -2.48752e-02),
    6: (96.5478, -1.26938e-02, -3.79789e-02, 3.12768e-01, -9.80981e-01, 1.77206e+00, -1.97913e+00, 1.33603e+00, -4.97609e-01, 7.82639e-02),
    7: (-17.0411, -1.06363e-01, 1.70212e-01, -5.64946e-02, -3.25848e-01, 7.05188e-01, -7.09486e-01, 3.92924e-01, -1.15145e-01, 1.39342e-02),
    8: (-13.7239, -1.11049e-01, 1.8657e-01, -2.08985e-01, 1.76193e-01, -1.19341e-01, 6.31895e-02, -2.37704e-02, 5.41712e-03, -5.72675e-04),
    9: (-164.302, -8.64501e-02, 3.4748e-02, 2.09517e-02, -4.63077e-02, 3.40498e-02, -1.24018e-02, 2.28917e-03, -1.85602e-04, 3.05241e-06),
    10: (-26.5028, 3.34824e-02, -8.28017e-02, 8.592e-02, -6.17315e-02, 2.82925e-02, -8.18218e-03, 1.42845e-03, -1.35575e-04, 5.31453e-06),
    11: (870.551, 3.67109e-02, -5.26961e-02, 4.10317e-02, -2.29268e-02, 8.4305e-03, -1.98677e-03, 2.88697e-04, -2.35902e-05, 8.29934e-07),
    12: (3.77833, -1.03816e-01, 3.18753e-02, -6.70346e-03, 2.06829e-03, -5.5687e-04, 8.95535e-05, -8.13693e-06, 3.91395e-07, -7.80368e-09),
    13: (-10.6574, -7.32948e-02, 2.82562e-02, -9.30417e-03, 2.33101e-03, -4.07056e-04, 4.68028e-05, -3.33675e-06, 1.32713e-07, -2.2365e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11262536B2/table-13")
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
