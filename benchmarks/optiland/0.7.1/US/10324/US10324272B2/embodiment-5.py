"""US10324272B2/embodiment-5: miniature camera lens, 7 elements, 6.14 mm, f/2.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.14 / 2.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.682, None),  # 1: stop
    (1.569, 1.146, (1.544, 56)),
    (-28.534, 0.119, None),
    (-29.021, 0.22, (1.639, 23.5)),
    (3.145, 0.386, None),  # 5
    (19.669, 0.22, (1.544, 56)),
    (8.498, 0.262, None),
    (38.821, 0.251, (1.639, 23.5)),
    (-493.736, 0.05, None),
    (41.278, 0.22, (1.639, 23.5)),  # 10
    (32.45, 0.837, None),
    (-10.664, 0.22, (1.544, 56)),
    (4.153, 0.106, None),
    (-59.542, 0.699, (1.639, 23.5)),
    (-15.95, 0.3, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.404, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.12365, 5.8271e-03, -6.3763e-03, 1.4323e-02, -1.0639e-02, 3.6856e-03, 0.0, 0.0),
    3: (32.18, -1.9868e-02, -6.3534e-03, 2.0386e-01, -3.3696e-01, 2.3524e-01, -6.29e-02, 0.0),
    4: (-73.778, -1.0468e-01, 1.9687e-01, 1.3133e-01, -5.4802e-01, 4.8783e-01, -1.5267e-01, 0.0),
    5: (-2.1902, -4.8086e-02, 2.8022e-01, -6.2654e-02, -1.074e-01, 9.6195e-02, 0.0, 0.0),
    6: (88.977, -9.1784e-03, 8.1007e-02, 1.3123e-01, -2.3367e-01, 1.5277e-01, -3.9541e-02, 0.0),
    7: (44.102, -1.7954e-02, 4.8278e-02, 6.5309e-02, -1.2345e-01, 8.3907e-02, -2.5082e-02, 0.0),
    8: (-90.0, -3.8648e-02, 8.2441e-05, 5.2653e-03, -3.0718e-04, 1.637e-03, -9.2505e-04, 0.0),
    9: (-45.0, 1.6073e-02, 5.5496e-03, 2.3053e-03, 2.4061e-04, 9.1951e-06, 4.7156e-04, 0.0),
    10: (-90.0, 1.4331e-02, 2.8971e-03, 5.1482e-04, 7.4312e-04, 1.7063e-05, -4.3989e-04, 0.0),
    11: (79.48, -1.233e-02, 5.7542e-03, 4.0339e-03, 5.4569e-04, -1.6016e-04, -2.0317e-04, 0.0),
    12: (33.324, -1.625e-01, -3.3733e-02, 7.8941e-02, -3.588e-02, 2.9813e-03, 1.6142e-03, -2.7677e-04),
    13: (1.3847, -1.7995e-01, 3.754e-02, 3.1167e-02, -2.7507e-02, 8.8434e-03, -1.3755e-03, 8.6482e-05),
    14: (-11.375, -1.1048e-01, 9.6567e-02, -4.8955e-02, 1.3969e-02, -2.3342e-03, 2.2344e-04, -9.6525e-06),
    15: (56.056, -1.1876e-01, 7.4522e-02, -3.2021e-02, 8.0596e-03, -1.1666e-03, 9.216e-05, -3.1195e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10324272B2/embodiment-5")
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
