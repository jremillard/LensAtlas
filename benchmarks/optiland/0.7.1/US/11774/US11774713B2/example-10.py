"""US11774713B2/example-10: miniature camera lens, 9 elements, 6.11 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.11 / 2
HALF_FIELD = 37.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.463, 0.882, (1.5443, 55.9)),  # 1: stop
    (27.709, 0.049, None),
    (5.548, 0.272, (1.6707, 19.2)),
    (3.322, 0.195, None),
    (4.744, 0.252, (1.6707, 19.2)),  # 5
    (4.308, 0.43, None),
    (25.133, 0.317, (1.5443, 55.9)),
    (17.138, 0.083, None),
    (91.364, 0.464, (1.5443, 55.9)),
    (34.191, 0.258, None),  # 10
    (16.195, 0.474, (1.5443, 55.9)),
    (-7.005, 0.196, None),
    (-3.014, 0.253, (1.6707, 19.2)),
    (-3.261, 0.082, None),
    (5.5, 0.365, (1.5443, 55.9)),  # 15
    (4.879, 0.411, None),
    (7.88, 1.249, (1.5443, 55)),
    (2.658, 0.26, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.677, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.2215, -5.797e-04, -5.454e-04, 5.973e-04, -5.806e-04, 1.924e-04, -1.583e-05, -8.913e-06),
    2: (0.0, -1.774e-02, 2.216e-02, -1.439e-02, 4.918e-03, -7.476e-04, -3.766e-05, 1.69e-05),
    3: (-16.63, -2.275e-02, 2.369e-02, -1.338e-02, 4.915e-03, -9.543e-04, 1.778e-04, -2.006e-05),
    4: (-12.01, 2.216e-02, -1.438e-02, 1.136e-02, -5.407e-03, 2.151e-03, -3.818e-04, 1.254e-04),
    5: (0.0, -5.867e-03, -2.603e-03, 6.406e-04, 4.342e-04, 1.459e-04, 1.105e-04, -2.291e-05),
    6: (0.0, -5.419e-03, 7.105e-04, 9.089e-04, 4.102e-04, 1.765e-04, 3.426e-05, -3.141e-05),
    7: (0.0, -1.911e-02, -1.075e-02, 2.839e-04, -2.629e-04, 3.276e-04, 1.037e-04, -2.675e-05),
    8: (0.0, -9.847e-03, -1.155e-02, -1.139e-03, 3.088e-04, 2.113e-04, 8.781e-05, -7.315e-05),
    9: (0.0, -1.61e-02, -2.563e-03, 1.59e-03, 1.052e-04, 4.675e-05, -5.285e-06, -3.078e-05),
    10: (0.0, -4.389e-02, -9.404e-05, 1.351e-03, 4.505e-04, 3.867e-05, -4.754e-05, -6.514e-07),
    11: (0.0, -4.553e-02, -1.065e-03, -2.18e-03, 7.176e-05, 3.139e-04, 3.497e-05, -1.927e-05),
    12: (0.0, -4.98e-02, 1.102e-02, -2.378e-03, -1.322e-03, 1.131e-03, -2.66e-04, 2.181e-05),
    13: (0.6866, -9.569e-03, 2.11e-02, -1.215e-02, 4.165e-03, -6.806e-04, 2.904e-05, 2.275e-06),
    14: (-2.009, -1.631e-02, 1.586e-02, -8.543e-03, 2.352e-03, -3.047e-04, 1.698e-05, -4.507e-07),
    15: (0.0, -2.322e-02, -1.611e-04, -1.07e-03, 3.023e-04, -5.917e-05, 5.569e-06, -2.21e-07),
    16: (0.0, -1.583e-02, -2.333e-04, -5.125e-04, 1.111e-04, -8.303e-06, -3.632e-08, 2.514e-08),
    17: (0.0, -7.197e-02, 1.515e-02, -1.782e-03, 1.451e-04, -8.439e-06, 3.143e-07, -5.534e-09),
    18: (-2.81, -4.789e-02, 1.154e-02, -2.086e-03, 2.372e-04, -1.594e-05, 5.787e-07, -8.735e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11774713B2/example-10")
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
