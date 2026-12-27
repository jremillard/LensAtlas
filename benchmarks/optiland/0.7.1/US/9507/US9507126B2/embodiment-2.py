"""US9507126B2/embodiment-2: miniature camera lens, 6 elements, 4.57 mm, f/1.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.57 / 1.62

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.436, 0.867, (1.544, 55.9)),  # 1
    (8.894, 0.111, None),
    (INF, -0.061, None),  # 3: stop
    (2.405, 0.246, (1.639, 23.5)),
    (1.528, 0.298, None),  # 5
    (3.47, 0.977, (1.544, 55.9)),
    (-4.513, 0.439, None),
    (-1.266, 0.34, (1.639, 23.5)),
    (-1.412, 0.03, None),
    (2.878, 0.449, (1.544, 55.9)),  # 10
    (2.584, 0.568, None),
    (-94.848, 0.806, (1.544, 55.9)),
    (3.421, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.235, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.76484, 5.6894e-03, -2.6939e-02, 2.8772e-02, -1.9781e-02, 6.574e-03, -9.0366e-04, 0.0),
    2: (29.658, 3.9496e-02, -1.1252e-01, 8.6642e-02, -3.6385e-02, 8.3999e-03, -9.7086e-04, 0.0),
    4: (-24.704, 1.2844e-01, -3.5147e-01, 3.3822e-01, -1.7584e-01, 5.1405e-02, -6.8829e-03, 0.0),
    5: (-8.5801, 1.4781e-01, -3.3751e-01, 3.4616e-01, -2.0178e-01, 6.5817e-02, -9.0148e-03, 0.0),
    6: (-52.329, 1.2804e-01, -2.1605e-01, 2.0304e-01, -1.3564e-01, 4.8501e-02, -6.5029e-03, 0.0),
    7: (-74.875, -1.2271e-01, 9.5305e-02, -1.2029e-01, 9.5949e-02, -4.656e-02, 1.2717e-02, -1.5192e-03),
    8: (-1.0402, 1.6034e-01, -2.2014e-01, 1.9561e-01, -9.0543e-02, 2.0693e-02, -1.8289e-03, 0.0),
    9: (-9.2152, -9.4291e-02, 3.431e-02, 5.2099e-03, -8.8832e-04, -3.0383e-03, 8.4999e-04, 0.0),
    10: (-2.6554, 1.1328e-03, -1.0129e-01, 7.9615e-02, -3.944e-02, 8.7214e-03, -6.1908e-04, 0.0),
    11: (-37.048, 9.7336e-02, -9.5679e-02, 4.4899e-02, -1.3023e-02, 2.1339e-03, -1.5192e-04, 0.0),
    12: (-90.0, -9.0959e-02, 6.5105e-02, -4.0714e-02, 2.1249e-02, -6.7756e-03, 1.1117e-03, -7.3151e-05),
    13: (-0.053282, -8.2904e-02, 3.1201e-02, -1.0878e-02, 2.5068e-03, -3.4946e-04, 2.5955e-05, -7.765e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9507126B2/embodiment-2")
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
