"""US11513320B2/example-15: miniature camera lens, 8 elements, 6.43 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.43 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.689, 0.284, (1.6707, 19.2)),  # 1
    (3.05, 1.078, None),
    (INF, -0.832, None),  # 3: stop
    (2.814, 1.406, (1.5348, 55.7)),
    (-16.759, 0.03, None),  # 5
    (2.424, 0.25, (1.6707, 19.2)),
    (2.017, 0.912, None),
    (-7.575, 0.552, (1.5348, 55.7)),
    (-9.039, 0.049, None),
    (264.095, 0.293, (1.6707, 19.2)),  # 10
    (55.628, 0.144, None),
    (-4.477, 0.487, (1.6707, 19.2)),
    (-6.626, 0.024, None),
    (1.979, 0.425, (1.5445, 56.4)),
    (3.324, 0.815, None),  # 15
    (4.643, 0.494, (1.5348, 55.7)),
    (2.029, 0.65, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.671, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, -1.777e-02, -1.158e-02, 6.099e-03, -1.534e-03, 1.273e-04, 4.552e-05, -1.581e-05, 1.936e-06, -8.78e-08),
    2: (0.0, -1.181e-02, -2.79e-02, 1.616e-02, -5.249e-03, 1.059e-03, -1.038e-04, -3.384e-06, 1.744e-06, -1.155e-07),
    4: (-3.033, 3.362e-02, -2.405e-02, 1.629e-02, -8.729e-03, 3.643e-03, -1.07e-03, 2.033e-04, -2.182e-05, 9.928e-07),
    5: (0.0, 5.791e-03, -1.61e-02, 1.495e-02, -8.823e-03, 3.581e-03, -9.38e-04, 1.514e-04, -1.192e-05, 9.955e-08),
    6: (-19.46, 1.238e-01, -1.985e-01, 1.962e-01, -1.399e-01, 6.948e-02, -2.269e-02, 4.628e-03, -5.252e-04, 2.287e-05),
    7: (-1.167, -3.018e-02, 9.488e-03, -3.682e-02, 5.33e-02, -3.999e-02, 1.727e-02, -4.115e-03, 5.142e-04, -3.286e-05),
    8: (6.403, -2.088e-02, 3.367e-02, -5.755e-02, 4.37e-02, -1.687e-02, 2.683e-03, 1.977e-04, -4.686e-05, -1.081e-05),
    9: (0.0, -3.487e-02, -3.394e-02, 1.102e-02, 2.819e-02, -2.832e-02, 1.195e-02, -2.624e-03, 3.026e-04, -1.543e-05),
    10: (0.0, 3.106e-04, -1.515e-01, 1.363e-01, -2.528e-02, -2.701e-02, 1.991e-02, -5.915e-03, 8.555e-04, -4.961e-05),
    11: (0.0, 8.815e-02, -1.857e-01, 1.599e-01, -7.53e-02, 1.939e-02, -2.104e-03, -1.318e-04, 5.357e-05, -3.691e-06),
    12: (0.0, 1.627e-01, -1.282e-01, 6.99e-02, -2.515e-02, 5.006e-03, -2.897e-04, -6.893e-05, 1.246e-05, -5.796e-07),
    13: (0.0, 5.394e-03, -8.505e-04, 6.931e-03, -6.267e-03, 2.556e-03, -5.859e-04, 8.069e-05, -6.409e-06, 2.277e-07),
    14: (-2.252, -4.381e-02, 1.898e-02, -1.723e-02, 8.384e-03, -2.517e-03, 4.804e-04, -5.517e-05, 3.31e-06, -7.219e-08),
    15: (0.0, 1.885e-02, -3.369e-02, 1.142e-02, -2.407e-03, 3.245e-04, -2.542e-05, 8.476e-07, 1.562e-08, -1.556e-09),
    16: (-0.3253, -1.305e-01, 3.932e-02, -8.653e-03, 1.404e-03, -1.564e-04, 1.165e-05, -5.695e-07, 1.701e-08, -2.577e-10),
    17: (-6.508, -6.934e-02, 2.177e-02, -5.226e-03, 8.962e-04, -1.049e-04, 8.091e-06, -3.924e-07, 1.063e-08, -1.162e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11513320B2/example-15")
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
