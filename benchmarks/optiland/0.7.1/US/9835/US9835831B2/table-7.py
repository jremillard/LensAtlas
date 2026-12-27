"""US9835831B2/table-7: miniature camera lens, 7 elements, 9.542 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 9.542 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.126953214, 1.214, (1.544, 55.96)),  # 1
    (14.77967651, 0.259, None),
    (INF, 0.57, None),  # 3: stop
    (7.744320593, 0.542, (1.642, 22.46)),
    (4.589392077, 0.44, None),  # 5
    (-27.72740863, 0.922, (1.544, 55.96)),
    (-7.003148313, 0.126, None),
    (-132.5407952, 1.087, (1.544, 55.96)),
    (-8.545788217, 1.661, None),
    (-2.747454197, 0.79, (1.642, 22.46)),  # 10
    (-3.590917294, 0.1, None),
    (6.331804041, 1.192, (1.544, 55.96)),
    (-32.79464874, 1.173, None),
    (-5.604046294, 0.602, (1.544, 55.96)),
    (8.705420907, 0.465, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.064649, 1.358278e-03, -1.537317e-04, 1.520498e-04, -4.144138e-05, 6.312734e-06, -4.305616e-07, 8.86667e-09),
    2: (-7.15663, -3.143285e-03, 8.40703e-04, -1.133322e-04, -1.780766e-05, 1.3619e-05, -2.475022e-06, 1.45949e-07),
    4: (-89.46824, 3.689773e-04, -1.086803e-02, 5.229602e-03, -1.496221e-03, 2.595275e-04, -2.472214e-05, 9.370067e-07),
    5: (0.8010624, -1.972531e-02, -5.320992e-04, 8.3318e-04, -2.811037e-04, 5.079297e-05, -4.585964e-06, 1.561873e-07),
    6: (13.57282, 3.8561e-03, -2.894203e-03, 7.813465e-04, -2.147279e-04, 4.02199e-05, -3.710161e-06, 1.33356e-07),
    7: (-0.9621586, 1.072596e-02, -8.790456e-03, 3.233125e-03, -7.17415e-04, 9.754134e-05, -7.750199e-06, 2.738341e-07),
    8: (46.56054, 1.070986e-02, -7.964556e-03, 2.848458e-03, -5.716041e-04, 6.824275e-05, -4.621737e-06, 1.338013e-07),
    9: (-15.06072, -2.328261e-03, -1.112969e-03, 3.524178e-04, -6.26138e-05, 9.114956e-06, -8.301954e-07, 2.944219e-08),
    10: (-0.8908616, 2.514134e-02, -8.683162e-03, 1.770667e-04, -2.367895e-04, 2.032129e-05, -1.025564e-06, 2.270383e-08),
    11: (-0.4153787, 1.533485e-02, -3.976145e-03, 6.061738e-04, -5.73169e-05, 3.435847e-06, -1.227677e-07, 2.01694e-09),
    12: (-1.440067, -1.483034e-02, 2.862703e-03, -3.83259e-04, 3.23237e-05, -1.903324e-06, 6.751249e-08, -1.00702e-09),
    13: (23.45828, -1.243722e-02, 3.05933e-03, -3.034689e-04, 1.36657e-05, -2.484401e-07, 1.0898e-10, 3.193e-11),
    14: (-0.02975038, -5.870219e-03, 1.800358e-03, -1.981376e-04, 1.226012e-05, -4.283668e-07, 7.95193e-09, -6.085e-11),
    15: (-0.3905794, -4.473415e-03, 3.399395e-04, -2.491328e-05, 1.188238e-06, -3.419726e-08, 5.3396e-10, -3.49e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9835831B2/table-7")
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


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
