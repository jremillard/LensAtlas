"""US10386611B2/embodiment-1: miniature camera lens, 7 elements, 3.798 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.798 / 2.2
HALF_FIELD = 38.39

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (1.5669, 0.209, (1.6713, 19.24)),
    (1.2521, 0.065, None),
    (2.2996, 0.456, (1.713, 53.94)),
    (45.1038, 0.03, None),  # 5
    (3.2866, 0.21, (1.6713, 19.24)),
    (2.7545, 0.444, None),
    (10.0562, 0.366, (1.6713, 19.24)),
    (5.6223, 0.214, None),
    (-7.1106, 1.087, (1.5352, 56.09)),  # 10
    (-0.9976, 0.03, None),
    (-84.8518, 0.242, (1.713, 53.94)),
    (20.3749, 0.256, None),
    (25.9785, 0.455, (1.5352, 56.09)),
    (1.1802, 0.571, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.0808, -3.6697e-02, -1.7449e-02, 5.6928e-02, -2.4105e-01, 2.8011e-01, -1.9095e-01, 7.2132e-02),
    3: (-3.3658, -2.4056e-02, -2.498e-02, -2.3537e-01, 4.7434e-01, -6.1745e-01, 4.5021e-01, -1.215e-01),
    4: (-12.819, 8.5114e-02, -9.9215e-02, 3.2114e-02, 1.8914e-01, -7.4265e-02, -1.3919e-01, 9.321e-02),
    5: (99.019, -3.435e-03, -1.3853e-01, 4.2156e-01, -3.2357e-01, 2.0982e-01, -2.0751e-01, 4.9098e-02),
    6: (0.0, -2.3142e-02, -2.2122e-01, 4.6716e-01, -5.4677e-01, 2.975e-01, -1.7503e-01, 3.9344e-02),
    7: (0.0, -4.7759e-02, -1.903e-02, -6.5718e-02, 9.364e-02, 1.7582e-04, -1.7357e-01, 1.3019e-01),
    8: (-100.13, -1.2155e-01, -9.6744e-03, -2.0197e-02, 3.0719e-02, 1.7967e-02, -3.6924e-02, 1.3236e-02),
    9: (4.6954, -9.3108e-02, 1.9086e-03, 2.5956e-03, 7.2971e-04, 2.1214e-03, -1.0692e-03, -1.6221e-04),
    10: (2.4879, 1.1522e-02, 2.3241e-02, -9.0801e-03, -3.6611e-04, 8.6143e-04, 1.4946e-05, -7.5255e-05),
    11: (-3.0472, -7.0004e-02, 3.1085e-02, -6.9998e-04, -3.4485e-04, -7.3665e-05, -1.8893e-05, 7.6662e-06),
    12: (98.895, -1.3822e-02, 1.6692e-03, -1.8354e-04, -2.8821e-04, 9.7025e-06, 4.9394e-06, 1.2265e-07),
    13: (16.15, -2.4596e-03, 1.0464e-04, -2.5172e-05, 1.3659e-06, 9.5417e-07, -1.0715e-07, -9.9909e-08),
    14: (-99.009, -8.7293e-03, 1.5907e-04, 1.9442e-04, 1.2412e-05, -1.1958e-06, -5.1492e-07, -8.1165e-08),
    15: (-6.4893, -2.2535e-02, 3.2669e-03, -3.3005e-04, -4.7588e-06, 1.3861e-06, 2.0176e-07, -3.1677e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10386611B2/embodiment-1")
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
