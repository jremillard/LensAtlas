"""US9256054B2/embodiment-8: miniature camera lens, 6 elements, 2.93 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.93 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.654, 0.328, (1.535, 56.3)),  # 1
    (2.378, 0.135, None),
    (INF, -0.1, None),  # 3: stop
    (1.984, 0.28, (1.544, 55.9)),
    (10.102, 0.05, None),  # 5
    (1.673, 0.24, (1.639, 23.5)),
    (1.227, 0.2, None),
    (-22.124, 0.342, (1.53, 55.8)),
    (-2.119, 0.351, None),
    (-1.574, 0.298, (1.65, 21.4)),  # 10
    (-1.893, 0.035, None),
    (1.743, 0.551, (1.535, 55.7)),
    (1.002, 0.4, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.34, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.5523, -1.2458e-01, -3.1126e-02, -3.1958e-01, 8.6527e-01, -8e-01, 2.4605e-01, 0.0),
    2: (-5.954, -2.4774e-01, -4.0416e-01, 1.3576e+00, 1.3522e-01, -3.8953e+00, 3.4663e+00, 0.0),
    4: (3.30376, 5.5346e-02, -2.4096e-01, 3.0831e-01, 1.9566e+00, -4.4133e+00, 1.924e+00, 0.0),
    5: (-6.2567, 3.9079e-02, 2.2635e-01, -2.3247e+00, 4.0103e+00, -1.253e+00, -1.0644e+00, 0.0),
    6: (-2.0859, -4.3556e-01, -1.6282e-02, -9.1492e-01, -1.1127e+00, 1.0512e+01, -9.4051e+00, 0.0),
    7: (-3.4971, -1.1844e-01, 2.1052e-01, -2.7519e+00, 9.8667e+00, -1.5998e+01, 1.083e+01, 0.0),
    8: (-60.751, 8.5888e-02, -1.764e-02, 1.4117e+00, -3.3976e+00, -2.6092e-01, 8.5725e+00, -8.3759e+00),
    9: (-1.1654, 4.5497e-02, -5.1903e-01, 2.6879e+00, -5.01e+00, 5.2499e+00, -2.3536e+00, 0.0),
    10: (-9.3926, 3.6404e-01, -2.4955e+00, 8.6608e+00, -2.2681e+01, 3.776e+01, -3.4557e+01, 1.279e+01),
    11: (-36.114, -5.6605e-01, 2.0714e+00, -5.6365e+00, 8.9988e+00, -8.103e+00, 3.7721e+00, -7.0561e-01),
    12: (-36.306, -5.2148e-01, 3.0761e-01, -6.6314e-02, 1.0139e-04, 3.8114e-03, 2.603e-04, -5.0645e-04),
    13: (-6.7479, -2.2968e-01, 1.3984e-01, -5.8197e-02, 8.8858e-03, 2.823e-04, -1.0305e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9256054B2/embodiment-8")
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
