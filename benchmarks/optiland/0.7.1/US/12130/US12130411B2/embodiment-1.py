"""US12130411B2/embodiment-1: miniature camera lens, 6 elements, 4.24 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.24 / 1.85
HALF_FIELD = 42.755

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.664, None),  # 1: stop
    (2.226, 0.648, (1.5444, 55.82)),
    (-93.674, 0.06, None),
    (4.648, 0.27, (1.68, 18.4)),
    (2.517, 0.509, None),  # 5
    (75.143, 0.35, (1.5444, 55.82)),
    (12.613, 0.148, None),
    (3.354, 0.3, (1.68, 18.4)),
    (2.932, 0.266, None),
    (38.025, 1.22, (1.5444, 55.82)),  # 10
    (-1.27, 0.44, None),
    (-10.334, 0.47, (1.5438, 56.03)),
    (1.459, 0.5, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.412, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.44757, 3.0186e-03, -1.3936e-04, -2.7618e-03, 5.8599e-04, -8.7617e-04, 0.0, 0.0, 0.0, 0.0),
    3: (90.0, 2.8481e-02, -3.5095e-02, 2.0629e-02, -9.3657e-03, 1.5437e-03, 0.0, 0.0, 0.0, 0.0),
    4: (5.1623, 4.3237e-03, -1.8513e-02, 2.4913e-02, -1.4074e-02, 5.4946e-03, 0.0, 0.0, 0.0, 0.0),
    5: (-2.4898, -4.4626e-03, 4.0686e-02, -9.8225e-02, 1.663e-01, -1.3883e-01, 4.7262e-02, 0.0, 0.0, 0.0),
    6: (85.0, -7.0048e-02, 2.4054e-01, -1.0608e+00, 2.5141e+00, -3.7299e+00, 3.3421e+00, -1.6677e+00, 3.555e-01, 0.0),
    7: (67.566, -2.3893e-01, 6.0093e-01, -1.4289e+00, 2.1794e+00, -2.2101e+00, 1.4044e+00, -5.0758e-01, 8.0022e-02, 0.0),
    8: (-29.467, -3.0919e-01, 5.742e-01, -1.0264e+00, 1.2258e+00, -9.778e-01, 4.8658e-01, -1.3765e-01, 1.9444e-02, -1.0417e-03),
    9: (-20.055, -2.2389e-01, 3.379e-01, -4.7893e-01, 4.7495e-01, -3.2712e-01, 1.5049e-01, -4.3516e-02, 7.1511e-03, -5.1175e-04),
    10: (-81.565, -8.1579e-02, 8.3933e-02, -8.4628e-02, 6.5508e-02, -3.6108e-02, 1.3282e-02, -3.0172e-03, 3.7885e-04, -2.0065e-05),
    11: (-2.3912, 7.6652e-03, -4.6636e-02, 4.7182e-02, -3.0701e-02, 1.3675e-02, -3.7346e-03, 5.9076e-04, -4.9818e-05, 1.7365e-06),
    12: (-9.617, -5.8862e-02, 1.1249e-02, -1.1834e-04, -1.8618e-04, 2.4714e-05, -1.3452e-06, 2.8021e-08, 0.0, 0.0),
    13: (-6.5924, -3.9116e-02, 9.5725e-03, -1.6955e-03, 1.6759e-04, -8.7835e-06, 1.7078e-07, 1.7335e-09, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12130411B2/embodiment-1")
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
