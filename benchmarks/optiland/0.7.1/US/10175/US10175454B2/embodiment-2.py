"""US10175454B2/embodiment-2: wide-angle lens, 6 elements, 2.52 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.52 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (-194.88, 2.034, (1.545, 56.1)),  # 1
    (4.535, 4.487, None),
    (95.607, 8.476, (1.584, 28.2)),
    (-14.1, 0.783, None),
    (5.536, 1.918, (1.544, 56)),  # 5
    (-4.97, 0.103, None),
    (INF, 0.02, None),  # 7: stop
    (5.323, 0.518, (1.669, 19.5)),
    (2.024, 0.168, None),
    (4.457, 1.152, (1.515, 56.5)),  # 10
    (-3.918, 2.169, None),
    (-5.307, 0.5, (1.559, 40.4)),
    (7.288, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.281, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (18.064, 2.0784e-04, -7.5806e-07, -1.0914e-09, 1.7267e-11, 0.0, 0.0, 0.0),
    2: (-0.41276, -7.1941e-04, 4.9096e-05, -1.6885e-06, 6.8456e-08, 0.0, 0.0, 0.0),
    3: (96.042, -1.994e-03, 3.6526e-05, -1.757e-06, 5.8412e-08, -4.2527e-10, 0.0, 0.0),
    4: (-3.8877, -2.1748e-03, 5.1077e-04, -6.0015e-05, 2.5902e-06, 7.0353e-09, 0.0, 0.0),
    5: (-19.417, 1.0044e-02, -3.5063e-03, 7.9047e-04, -1.8205e-04, 0.0, 0.0, 0.0),
    6: (-19.864, 9.0805e-03, -1.1585e-02, -2.2294e-03, 2.2422e-03, -3.3813e-04, -7.8272e-06, 0.0),
    8: (13.044, -4.9119e-02, 1.8217e-02, -3.9926e-02, 2.0728e-02, -4.395e-03, 0.0, 0.0),
    9: (-2.8383, -6.2562e-02, 6.6494e-02, -6.3068e-02, 2.5444e-02, -3.3988e-03, -1.5553e-04, 0.0),
    10: (2.9652, -1.9916e-02, 2.6946e-02, 5.2778e-03, -2.8732e-02, 2.1958e-02, -6.8355e-03, 7.6596e-04),
    11: (-10.587, -1.4898e-02, 9.7278e-03, -4.4032e-04, 2.799e-03, -2.3766e-03, 1.241e-03, -2.1975e-04),
    12: (3.2887, -4.7163e-02, 2.5386e-02, -1.0651e-02, 3.19e-03, -6.0364e-04, 6.2912e-05, -2.6045e-06),
    13: (-10.824, -3.8404e-02, 1.4447e-02, -4.3961e-03, 8.6908e-04, -1.0736e-04, 7.2823e-06, -2.0836e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10175454B2/embodiment-2")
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
