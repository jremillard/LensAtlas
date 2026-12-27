"""US9482844B2/embodiment-2: miniature camera lens, 5 elements, 3.83 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.83 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.419, None),  # 1: stop
    (1.449, 0.634, (1.544, 55.9)),
    (12.204, 0.05, None),
    (6.255, 0.24, (1.639, 23.5)),
    (2.169, 0.471, None),  # 5
    (21.444, 0.25, (1.639, 23.5)),
    (18.079, 0.475, None),
    (-9.722, 0.612, (1.544, 55.9)),
    (-1.227, 0.49, None),
    (-2.989, 0.3, (1.544, 55.9)),  # 10
    (2.065, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.262, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-5.5257, 2.3413e-01, -2.1382e-01, 3.7134e-01, -5.1392e-01, 4.2616e-01, -1.5337e-01),
    3: (-89.998, -2.7687e-01, 8.5244e-01, -1.4724e+00, 1.5409e+00, -9.1087e-01, 2.1974e-01),
    4: (17.81, -4.2422e-01, 1.2402e+00, -2.1096e+00, 2.2877e+00, -1.4317e+00, 3.9795e-01),
    5: (3.1367, -2.3118e-01, 6.3288e-01, -1.1647e+00, 1.6026e+00, -1.4016e+00, 6.1333e-01),
    6: (-5.33, -2.702e-01, -4.556e-02, 8.9944e-02, -2.8315e-01, 1.9881e-01, 0.0),
    7: (-89.997, -2.1332e-01, -3.1299e-02, 6.1223e-02, -1.0256e-01, 5.1882e-02, 1.3617e-02),
    8: (-74.584, -2.9226e-02, 6.5553e-02, -7.8886e-02, 4.825e-02, -1.4196e-02, 1.5731e-03),
    9: (-3.3655, -3.2794e-02, 5.5136e-02, -1.2247e-02, -1.1795e-03, 6.0072e-04, -5.4513e-05),
    10: (-0.78988, 9.0244e-03, -1.7787e-02, 1.2624e-02, -3.1e-03, 3.4201e-04, -1.4412e-05),
    11: (-12.933, -4.5957e-02, 1.0882e-02, -2.3163e-03, 1.9912e-04, 6.3036e-06, -9.9975e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9482844B2/embodiment-2")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 11, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[10:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
