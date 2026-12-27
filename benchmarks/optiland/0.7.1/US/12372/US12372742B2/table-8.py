"""US12372742B2/table-8: miniature camera lens, 5 elements, 2.46 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.46 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.0002372, None),  # 1: stop
    (9.194, 0.64, (1.743, 49.3)),
    (-7.803, 0.088, None),
    (3.742, 0.299, (1.671, 19.25)),
    (1.523, 0.085, None),  # 5
    (1.374, 0.533, (1.743, 49.3)),
    (3.115, 0.383, None),
    (-3.343, 0.596, (1.743, 49.3)),
    (-0.846, 0.049, None),
    (2.627, 0.373, (1.69, 31.02)),  # 10
    (0.701, 0.646, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (63.934, -9.6212e-02, -5.2263e-02, 0.0, 0.0),
    3: (60.966, -2.3287e-01, 1.129e-01, 0.0, 0.0),
    4: (12.658, -2.4258e-01, 1.0607e-01, 4.7867e-02, -9.7986e-02),
    5: (-14.704, -3.9891e-02, 1.5011e-01, -1.5508e-01, 5.9947e-02),
    6: (-9.6439, -4.3622e-02, -3.708e-03, 0.0, 0.0),
    7: (-1.0356, -5.8072e-02, -6.8305e-02, 0.0, 0.0),
    8: (4.2287, 1.9805e-01, -5.7716e-02, 0.0, 0.0),
    9: (-5.1957, -3.2105e-02, 5.3275e-02, 0.0, 0.0),
    10: (2.798, -2.1212e-01, -3.5094e-02, 0.0, 0.0),
    11: (-5.649, -1.0197e-01, 1.378e-02, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12372742B2/table-8")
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
