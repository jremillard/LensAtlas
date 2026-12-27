"""US11156803B2/embodiment-8: miniature camera lens, 6 elements, 3.16 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 380.0
STOP = 1
EPD = 3.16 / 2.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.28, None),  # 1: stop
    (1.193, 0.503, (1.545, 56.1)),
    (4.276, 0.055, None),
    (11.304, 0.213, (1.669, 19.4)),
    (3.494, 0.159, None),  # 5
    (INF, 0.059, None),
    (5.132, 0.287, (1.544, 56)),
    (9.303, 0.241, None),
    (19.575, 0.269, (1.566, 37.4)),
    (3.818, 0.195, None),  # 10
    (1.428, 0.442, (1.544, 56)),
    (11.013, 0.5, None),
    (-1.349, 0.34, (1.534, 55.9)),
    (14.278, 0.15, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.118, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.72128, -5.3073e-02, -1.1364e-01, 4.8552e-01, -2.0669e+00, 3.4082e+00, -2.4834e+00, 0.0, 0.0, 0.0),
    3: (-9.7719, -2.5748e-01, 3.5462e-01, 1.1458e-01, -7.5292e-01, 3.8165e-02, 3.4426e-01, 0.0, 0.0, 0.0),
    4: (6.2607, -3.3764e-01, 9.5334e-01, -6.7982e-01, -3.4603e-01, 5.7889e-01, 0.0, 0.0, 0.0, 0.0),
    5: (-23.542, -6.3789e-02, 6.0385e-01, 3.5519e-01, -3.367e+00, 6.0158e+00, -2.885e+00, 0.0, 0.0, 0.0),
    7: (4.5406, -2.7397e-01, 4.2928e-02, -6.3594e-02, 3.4743e-02, -1.4969e+00, 2.4849e+00, 0.0, 0.0, 0.0),
    8: (46.72, -1.7711e-01, -8.2431e-01, 6.6076e+00, -2.9563e+01, 7.4231e+01, -1.0713e+02, 8.2588e+01, -2.5885e+01, 0.0),
    9: (0.0, -4.6104e-01, 1.0609e+00, -2.1299e+00, 2.9424e+00, -2.9593e+00, 1.821e+00, -4.6578e-01, 0.0, 0.0),
    10: (-2.5195, -8.7756e-01, 1.6267e+00, -2.2716e+00, 2.3133e+00, -1.4794e+00, 5.4101e-01, -1.0028e-01, 6.8274e-03, 0.0),
    11: (-7.0306, -2.4521e-01, 1.1201e-01, -9.2664e-02, 1.7112e-01, -2.6688e-01, 2.1809e-01, -9.1556e-02, 1.9085e-02, -1.5751e-03),
    12: (0.0, 3.2732e-02, -3.0365e-01, 5.2184e-01, -4.9384e-01, 2.8305e-01, -1.0099e-01, 2.1931e-02, -2.6534e-03, 1.3718e-04),
    13: (-4.0113, -3.2106e-01, 4.132e-01, -2.3392e-01, 7.4621e-02, -1.3535e-02, 1.1783e-03, 4.7703e-06, -9.0268e-06, 5.0036e-07),
    14: (12.994, -2.0305e-01, 2.1929e-01, -1.4239e-01, 5.6085e-02, -1.4657e-02, 2.6394e-03, -3.1498e-04, 2.2079e-05, -6.7805e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11156803B2/embodiment-8")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
