"""US11513320B2/example-10: miniature camera lens, 8 elements, 6.96 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.96 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.746, 0.324, (1.6707, 19.2)),  # 1
    (3.03, 1.029, None),
    (INF, -0.76, None),  # 3: stop
    (2.81, 1.399, (1.5348, 55.7)),
    (-14.143, 0.03, None),  # 5
    (2.373, 0.25, (1.6707, 19.2)),
    (2.091, 0.954, None),
    (-5.974, 0.361, (1.5348, 55.7)),
    (-6.866, 0.042, None),
    (148.893, 0.272, (1.6707, 19.2)),  # 10
    (-144.229, 0.126, None),
    (-4.542, 0.514, (1.6707, 19.2)),
    (-4.443, 0.091, None),
    (3.172, 0.352, (1.5445, 56.4)),
    (2.793, 1.045, None),  # 15
    (4.341, 0.393, (1.5348, 55.7)),
    (2.108, 0.876, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.405, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, -1.967e-02, -1.179e-02, 6.054e-03, -1.547e-03, 1.318e-04, 4.469e-05, -1.565e-05, 1.969e-06, -9.875e-08),
    2: (0.0, -1.077e-02, -2.822e-02, 1.611e-02, -5.263e-03, 1.061e-03, -1.053e-04, -3.162e-06, 1.761e-06, -1.2e-07),
    4: (-1.716, 2.759e-02, -1.982e-02, 1.442e-02, -8.509e-03, 3.873e-03, -1.12e-03, 1.773e-04, -1.07e-05, -2.204e-07),
    5: (0.0, -6.334e-03, -4.042e-03, 1.109e-02, -8.306e-03, 3.682e-03, -9.654e-04, 1.421e-04, -9.614e-06, -6.624e-08),
    6: (-16.46, 1.174e-01, -1.595e-01, 1.601e-01, -1.215e-01, 6.726e-02, -2.409e-02, 4.759e-03, -3.564e-04, -1.334e-05),
    7: (-0.6055, -1.763e-02, 8.971e-03, -3.567e-02, 5.062e-02, -3.649e-02, 1.671e-02, -4.695e-03, 6.601e-04, -3.822e-05),
    8: (14.11, -1.126e-02, 3.281e-02, -5.422e-02, 3.196e-02, -3.88e-03, 2.355e-04, -1.114e-03, 4.388e-04, -4.854e-05),
    9: (0.0, -5.56e-02, -3.403e-02, 6.253e-03, 3.597e-02, -2.771e-02, 1.017e-02, -2.206e-03, 3.131e-04, -3.413e-05),
    10: (0.0, -1.943e-02, -1.641e-01, 1.509e-01, -2.942e-02, -2.536e-02, 1.918e-02, -6.104e-03, 1.057e-03, -8.708e-05),
    11: (0.0, 7.385e-02, -2.035e-01, 1.679e-01, -7.829e-02, 2.058e-02, -2.2e-03, -1.022e-04, 2.605e-05, -8.107e-07),
    12: (0.0, 1.164e-01, -1.3e-01, 6.267e-02, -2.028e-02, 4.56e-03, -2.81e-04, -4.754e-06, -3.392e-05, 5.772e-06),
    13: (0.0, 1.941e-02, -2.239e-02, 9.357e-03, -3.956e-03, 2.203e-03, -6.722e-04, 8.538e-05, -8.13e-07, -4.76e-07),
    14: (-0.115, -8.556e-02, -2.833e-03, 2.029e-03, 1.368e-03, -7.475e-04, 2.193e-04, -6.245e-05, 1.192e-05, -9.623e-07),
    15: (0.0, -6.135e-02, -3.313e-03, 6.307e-03, -2.16e-03, 3.821e-04, -3.495e-05, 4.394e-07, 2.008e-07, -1.329e-08),
    16: (0.5092, -1.326e-01, 4.669e-02, -1.099e-02, 1.598e-03, -1.558e-04, 1.2e-05, -7.062e-07, 1.201e-08, 9.18e-10),
    17: (-7.88, -6.851e-02, 2.301e-02, -5.517e-03, 8.983e-04, -1.034e-04, 8.129e-06, -3.922e-07, 8.671e-09, 2.399e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11513320B2/example-10")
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
