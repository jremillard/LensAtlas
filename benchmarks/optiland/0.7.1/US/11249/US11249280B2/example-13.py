"""US11249280B2/example-13: miniature camera lens, 7 elements, 4.1 mm, f/1.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 4.1 / 1.67
HALF_FIELD = 40.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.782893, 0.704778, (1.5441, 56.1138)),  # 1
    (10.92187, 0.1, None),  # 2: stop
    (7.583649, 0.22, (1.6612, 20.3532)),
    (3.033178, 0.30485, None),
    (6.242392, 0.451648, (1.5441, 56.1138)),  # 5
    (14.50542, 0.217837, None),
    (10.85441, 0.292985, (1.5441, 56.1138)),
    (21.62499, 0.244924, None),
    (-3.38391, 0.281835, (1.6612, 20.3532)),
    (-2.86511, 0.1, None),  # 10
    (33.58577, 0.586991, (1.5441, 56.1138)),
    (-2.16115, 0.361746, None),
    (-5.18033, 0.32, (1.5441, 56.1138)),
    (1.65, 0.152408, None),
    (INF, 0.11, (1.5183, 64.1664)),  # 15
    (INF, 0.65, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.8428, 7.1e-03, 7.69e-02, -2.159e-01, 3.706e-01, -3.764e-01, 2.225e-01, -7.02e-02, 8.9e-03, 0.0),
    2: (23.94, -3.5e-02, 3.69e-02, -1.59e-02, 1.1e-03, -2.17e-02, 3.38e-02, -1.83e-02, 3.2e-03, 0.0),
    3: (-0.7299, -9.68e-02, 1.436e-01, -1.236e-01, 7.58e-02, -3.8e-02, 2.58e-02, -1.34e-02, 2.6e-03, 0.0),
    4: (-0.805, -5.67e-02, 3.7e-03, 4.377e-01, -1.2985e+00, 1.9916e+00, -1.7112e+00, 7.871e-01, -1.5e-01, 0.0),
    5: (0.0, -5.94e-02, 8.05e-02, -3.116e-01, 5.862e-01, -6.888e-01, 4.848e-01, -1.847e-01, 2.97e-02, 0.0),
    6: (0.0, -7.96e-02, 4.92e-02, -1.363e-01, 1.557e-01, -1.354e-01, 6.58e-02, -1.01e-02, -1.7e-03, 0.0),
    7: (53.254, -1.627e-01, -9.04e-02, 3.621e-01, -7.622e-01, 9.21e-01, -6.509e-01, 2.496e-01, -3.98e-02, 0.0),
    8: (-99.0, -9.06e-02, -2.132e-01, 4.899e-01, -7.712e-01, 8.152e-01, -4.991e-01, 1.581e-01, -1.99e-02, 0.0),
    9: (-62.683, -6.74e-02, 1.744e-01, -4.494e-01, 5.071e-01, -2.897e-01, 8.56e-02, -1.21e-02, 6e-04, 0.0),
    10: (-0.2348, 1.907e-01, -2.275e-01, 1.051e-01, -1.54e-02, -3e-03, 1.3e-03, -1e-04, 6e-06, 0.0),
    11: (-99.0, 1.619e-01, -2.076e-01, 1.398e-01, -6.74e-02, 2.02e-02, -3.4e-03, 3e-04, -1e-05, 0.0),
    12: (-4.0611, 1.384e-01, -1.115e-01, 5.43e-02, -1.88e-02, 4.4e-03, -6e-04, 5e-05, -2e-06, 0.0),
    13: (-1.1327, -9.36e-02, -5.32e-02, 6.97e-02, -2.72e-02, 5.6e-03, -7e-04, 4e-05, -1e-06, 0.0),
    14: (-1.172, -2.591e-01, 1.54e-01, -7.38e-02, 2.66e-02, -6.7e-03, 1.1e-03, -1e-04, 7e-06, -2e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11249280B2/example-13")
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
