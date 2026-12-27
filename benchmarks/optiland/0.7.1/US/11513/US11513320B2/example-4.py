"""US11513320B2/example-4: miniature camera lens, 8 elements, 6.57 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.57 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.712, 0.329, (1.6707, 19.2)),  # 1
    (2.982, 1.013, None),
    (INF, -0.762, None),  # 3: stop
    (2.801, 1.388, (1.5348, 55.7)),
    (-16.273, 0.03, None),  # 5
    (2.397, 0.25, (1.6707, 19.2)),
    (2.052, 0.891, None),
    (-13.553, 0.715, (1.5348, 55.7)),
    (-6.162, 0.047, None),
    (116.812, 0.282, (1.6707, 19.2)),  # 10
    (-244.882, 0.123, None),
    (-4.249, 0.503, (1.6707, 19.2)),
    (-5.103, 0.018, None),
    (3.102, 0.338, (1.5445, 56.4)),
    (2.821, 1.048, None),  # 15
    (4.639, 0.413, (1.5348, 55.7)),
    (2.064, 0.347, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.706, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, -1.902e-02, -1.16e-02, 6.102e-03, -1.536e-03, 1.287e-04, 4.543e-05, -1.58e-05, 1.934e-06, -9.021e-08),
    2: (0.0, -1.176e-02, -2.772e-02, 1.617e-02, -5.266e-03, 1.06e-03, -1.046e-04, -3.205e-06, 1.762e-06, -1.228e-07),
    4: (-5.572, 4.837e-02, -2.702e-02, 1.673e-02, -8.74e-03, 3.669e-03, -1.071e-03, 1.985e-04, -2.084e-05, 9.693e-07),
    5: (0.0, 1.612e-02, -2.168e-02, 1.866e-02, -1.035e-02, 3.909e-03, -9.266e-04, 1.157e-04, -2.307e-06, -6.377e-07),
    6: (-18.04, 1.45e-01, -1.812e-01, 1.829e-01, -1.356e-01, 6.973e-02, -2.317e-02, 4.522e-03, -4.388e-04, 1.306e-05),
    7: (-1.125, -1.136e-02, 2.478e-02, -4.343e-02, 5.26e-02, -3.802e-02, 1.715e-02, -4.515e-03, 5.761e-04, -2.21e-05),
    8: (71.33, -2.119e-02, 2.601e-02, -4.376e-02, 3.878e-02, -1.74e-02, 3.757e-03, -4.421e-05, -1.015e-04, 6.838e-06),
    9: (0.0, -7.292e-02, 5.781e-04, -2.429e-03, 3.069e-02, -2.846e-02, 1.171e-02, -2.548e-03, 3.38e-04, -2.921e-05),
    10: (0.0, -1.056e-02, -1.371e-01, 1.188e-01, -1.923e-02, -2.801e-02, 1.972e-02, -5.787e-03, 8.749e-04, -5.998e-05),
    11: (0.0, 1.06e-01, -2.164e-01, 1.699e-01, -7.708e-02, 1.943e-02, -2.01e-03, -1.341e-04, 4.631e-05, -2.757e-06),
    12: (0.0, 1.175e-01, -1.372e-01, 7.718e-02, -2.44e-02, 4.777e-03, -4.31e-04, -5.671e-05, 1.848e-05, -1.303e-06),
    13: (0.0, -1.866e-03, -2.422e-02, 1.895e-02, -7.334e-03, 2.393e-03, -6.015e-04, 8.502e-05, -5.006e-06, 3.303e-08),
    14: (0.1176, -8.206e-02, 6.218e-03, -6.709e-03, 5.93e-03, -2.283e-03, 4.629e-04, -5.316e-05, 3.968e-06, -2.013e-07),
    15: (0.0, -2.421e-02, -1.724e-02, 8.94e-03, -2.263e-03, 3.287e-04, -2.738e-05, 8.427e-07, 6.298e-08, -5.571e-09),
    16: (-0.466, -1.133e-01, 4.628e-02, -1.147e-02, 1.686e-03, -1.536e-04, 1.086e-05, -7.163e-07, 9.748e-09, 1.753e-09),
    17: (-6.672, -5.926e-02, 2.218e-02, -5.504e-03, 9.034e-04, -1.035e-04, 8.197e-06, -4.041e-07, 8.667e-09, 3.197e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11513320B2/example-4")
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
