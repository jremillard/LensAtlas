"""US9366847B2/embodiment-3: miniature camera lens, 7 elements, 5.38 mm, f/1.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.38 / 1.73

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.519, None),  # 1: stop
    (2.654, 0.687, (1.544, 55.9)),
    (14.875, 0.05, None),
    (-96.942, 0.526, (1.514, 56.8)),
    (-32.999, 0.05, None),  # 5
    (2.864, 0.33, (1.64, 23.3)),
    (1.917, 0.577, None),
    (18.964, 1.187, (1.544, 55.9)),
    (-1.776, 0.071, None),
    (-1.409, 0.643, (1.64, 23.3)),  # 10
    (-1.829, 0.05, None),
    (-8.873, 0.4, (1.64, 23.3)),
    (-17.994, 1.073, None),
    (-32.658, 0.5, (1.535, 55.7)),
    (2.551, 0.5, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.252, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.7181, 9.5611e-03, 3.7019e-03, -2.1882e-03, 1.6773e-04, 5.6189e-04, -1.6823e-04, 1.2862e-05),
    3: (1.1104, -2.409e-02, 1.8135e-02, -7.5777e-03, 5.475e-03, 5.6842e-04, -7.5474e-04, 7.4297e-05),
    4: (-20.0, -3.4435e-03, 2.0716e-02, -1.629e-02, 1.1487e-02, -5.6982e-04, -1.2285e-03, 2.333e-04),
    5: (-1.0, 3.6835e-02, -1.3171e-02, 4.7648e-03, -6.6511e-03, 5.3854e-03, -2.1163e-03, 3.5464e-04),
    6: (-0.089149, -7.0674e-02, 2.5334e-02, -2.6272e-02, 1.4841e-02, -5.2035e-03, 1.0445e-03, -7.4689e-05),
    7: (-1.994, -5.7775e-02, 3.3846e-02, -1.8688e-02, 5.8132e-03, -5.0051e-04, -6.4496e-05, 3.2961e-06),
    8: (-1.0, -9.4863e-03, 3.0457e-03, -1.0812e-02, 1.3845e-02, -8.6161e-03, 2.5655e-03, -2.8547e-04),
    9: (-3.4848, 8.5885e-03, -2.9727e-02, 1.7657e-02, -2.4281e-03, -1.5652e-03, 6.3476e-04, -6.4192e-05),
    10: (-1.3857, 1.2328e-01, -7.7829e-02, 4.2569e-02, -1.5673e-02, 3.4435e-03, -3.7128e-04, 1.1565e-05),
    11: (-3.6772, 5.9384e-02, -3.0931e-02, 1.1483e-02, -3.9964e-03, 8.0624e-04, -6.7726e-05, 7.2106e-07),
    12: (-9.9342, -1.312e-02, 4.5857e-03, -7.5794e-03, 4.3871e-03, -1.5578e-03, 2.7939e-04, -1.8643e-05),
    13: (-20.0, -6.5533e-02, 3.0002e-02, -1.1493e-02, 2.9666e-03, -4.1297e-04, 2.8544e-05, -7.8531e-07),
    14: (2.6238, -8.3641e-02, 1.6838e-02, -6.8703e-04, -1.7616e-04, 2.9158e-05, -1.8236e-06, 4.332e-08),
    15: (-9.2828, -3.3705e-02, 7.265e-03, -9.9339e-04, 8.0847e-05, -3.98e-06, 1.1008e-07, -1.3508e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366847B2/embodiment-3")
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
