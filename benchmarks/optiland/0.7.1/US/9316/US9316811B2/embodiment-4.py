"""US9316811B2/embodiment-4: miniature camera lens, 6 elements, 5.22 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.22 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.304, None),  # 1: stop
    (1.937, 0.776, (1.544, 55.9)),
    (-14.933, 0.06, None),
    (-4.199, 0.28, (1.634, 23.8)),
    (-25.196, 0.358, None),  # 5
    (7.136, 0.287, (1.544, 55.9)),
    (6.542, 0.377, None),
    (-216.942, 0.326, (1.634, 23.8)),
    (224.863, 0.356, None),
    (-31.804, 0.619, (1.607, 26.6)),  # 10
    (15.434, 0.177, None),
    (3.45, 1.261, (1.535, 55.7)),
    (2.376, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.586, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.03621, -2.4738e-03, -1.0983e-02, 1.6634e-02, -2.8096e-02, 1.7629e-02, -5.6132e-03, -5.2751e-04),
    3: (-90.0, -6.2001e-02, 8.1703e-02, -9.9086e-02, 8.55e-02, -5.0606e-02, 1.1242e-02, -2.0947e-05),
    4: (-47.175, -9.0087e-02, 2.2236e-01, -2.7255e-01, 2.2867e-01, -1.0831e-01, 2.1304e-02, 5.8616e-05),
    5: (-68.681, 2.2476e-02, 3.0846e-02, 1.2597e-02, -6.3525e-02, 6.3478e-02, -1.8899e-02, -2.5705e-04),
    6: (-90.0, -4.0809e-02, -3.8188e-02, 9.1279e-02, -1.1648e-01, 7.8919e-02, -1.7622e-02, 5.6251e-05),
    7: (-1.0, -5.8868e-02, 2.916e-02, -4.8148e-02, 2.3891e-02, 1.1239e-02, -1.7569e-02, 6.2733e-03),
    8: (1.0, -5.7355e-02, 3.137e-02, -5.2979e-02, 2.2514e-02, -5.8119e-03, -9.3102e-04, -5.0454e-04),
    9: (1.0, -4.058e-02, -1.4675e-02, 8.5632e-03, -1.8917e-02, 1.8787e-02, -9.6624e-03, 2.0587e-03),
    10: (-32.76, 4.4646e-02, -9.4895e-02, 5.9259e-02, -3.4086e-02, 1.129e-02, -1.7159e-03, 5.5278e-05),
    11: (-37.7, -1.9163e-02, 7.7369e-03, -9.3279e-03, 3.8273e-03, -7.4676e-04, 7.2225e-05, -2.8439e-06),
    12: (-11.888, -1.0803e-01, 3.9914e-02, -9.4207e-03, 1.4482e-03, -1.3346e-04, 6.6202e-06, -1.3565e-07),
    13: (-1.3938, -8.0849e-02, 2.2553e-02, -4.9856e-03, 7.2944e-04, -6.6068e-05, 3.243e-06, -6.4201e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9316811B2/embodiment-4")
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
