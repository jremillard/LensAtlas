"""US10914919B2/embodiment-7: miniature camera lens, 7 elements, 6.39 mm, f/1.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.39 / 1.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.909, None),  # 1: stop
    (2.095, 1.325, (1.534, 55.9)),
    (-94.432, 0.223, None),
    (7.856, 0.235, (1.66, 20.4)),
    (5.431, 0.205, None),  # 5
    (18.305, 0.161, (1.695, 17.7)),
    (4.845, 0.32, None),
    (63.136, 0.253, (1.688, 18.7)),
    (8.732, 0.057, None),
    (7.183, 0.161, (1.695, 17.7)),  # 10
    (6.704, 0.873, None),
    (-312.5, 0.549, (1.688, 18.7)),
    (-4.869, 0.735, None),
    (89.286, 0.316, (1.529, 45.4)),
    (2.887, 0.386, None),  # 15
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.545, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.17362, 3.817e-04, 1.0044e-03, -4.3383e-04, 1.6118e-04, -1.2772e-05, 0.0, 0.0),
    3: (-90.0, 4.5427e-03, 2.3914e-03, -7.1639e-04, -1.6157e-04, 5.7782e-05, 0.0, 0.0),
    4: (-67.46, -9.563e-03, 7.8842e-03, 3.9243e-03, 1.2498e-03, -7.393e-03, 4.0396e-03, -6.3294e-04),
    5: (-41.429, -1.1446e-02, -2.9957e-02, 6.6998e-02, -4.2177e-02, 5.1685e-04, 7.9096e-03, -1.9271e-03),
    6: (-61.72, -1.5957e-02, -4.5981e-02, 1.2702e-01, -1.2083e-01, 5.4741e-02, -9.7476e-03, 0.0),
    7: (-22.783, 2.6746e-02, -3.5181e-02, 1.14e-01, -1.2446e-01, 7.5083e-02, -1.7299e-02, 0.0),
    8: (2.5645, -4.8283e-02, 9.6039e-02, -9.5603e-02, 5.0627e-02, -4.0517e-03, -2.8957e-03, 0.0),
    9: (-28.709, -6.9702e-02, 1.9342e-01, -1.9463e-01, 9.5142e-02, -1.8223e-02, 9.4324e-04, 0.0),
    10: (2.4541, -4.4539e-02, 6.7099e-02, -4.2421e-02, 1.0635e-02, 0.0, 0.0, 0.0),
    11: (-0.76453, -1.217e-03, -2.4544e-02, 3.8678e-02, -1.2949e-02, 0.0, 0.0, 0.0),
    12: (74.649, -1.5054e-02, -1.3138e-02, 8.5432e-03, -9.2487e-03, 4.3017e-03, -5.931e-04, 0.0),
    13: (-2.5409, -1.7423e-02, -1.7187e-03, -1.8568e-03, -3.1682e-03, 2.5942e-03, -7.8345e-04, 1.0427e-04),
    14: (-8.0953, -2.1383e-01, 1.844e-01, -1.2539e-01, 5.6104e-02, -1.6013e-02, 2.6405e-03, -1.9025e-04),
    15: (-25.493, -1.1508e-01, 8.5021e-02, -4.9411e-02, 1.8211e-02, -4.1707e-03, 5.3489e-04, -2.9397e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10914919B2/embodiment-7")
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
