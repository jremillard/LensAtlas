"""US7274518B1/embodiment-1: miniature camera lens, 4 elements, 3.85 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.85 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.02, None),  # 1: stop
    (1.75798, 0.609, (1.543, 60.3)),
    (99.87, 0.247, None),
    (-100.0, 0.429, (1.606, 26.6)),
    (3.071, 0.534, None),  # 5
    (-2.51471, 0.529, (1.53, 55.8)),
    (-1.74459, 0.07, None),
    (1.14253, 0.521, (1.53, 55.8)),
    (0.98254, 0.45, None),
    (INF, 0.3, (1.517, 64.1)),  # 10
    (INF, 0.4, None),
    (INF, 0.55, (1.517, 64.1)),
    (INF, 0.304, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.188592, 8.13905e-03, -4.06376e-02, 5.04608e-02, -2.48135e-04, 0.0),
    3: (0.0, -2.35664e-02, 1.75148e-02, -4.68464e-02, 1.44328e-01, 0.0),
    4: (-1.0, -3.11759e-02, -2.29712e-01, 4.19668e-01, -1.425e-01, 0.0),
    5: (3.7254, 5.91267e-02, -2.55755e-01, 2.74685e-01, -1.05927e-01, 2.25516e-02),
    6: (-19.3123, 3.03524e-01, -2.47497e-01, 8.81763e-02, -8.67488e-03, -8.94778e-03),
    7: (-0.661402, 1.8763e-01, 5.13582e-03, -3.97924e-02, 6.98065e-03, 0.0),
    8: (-3.27334, -1.0284e-01, 2.63414e-02, -6.22869e-03, 4.2288e-04, 0.0),
    9: (-3.41895, -1.03449e-01, 3.26416e-02, -1.16731e-02, 2.23362e-03, -2.08398e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US7274518B1/embodiment-1")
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
