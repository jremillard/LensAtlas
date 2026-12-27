"""US8358473B2/table-16: miniature camera lens, 4 elements, 3.52 mm, f/3.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.52 / 3.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.03, None),  # 1: stop
    (1.26904, 0.542, (1.544, 55.9)),
    (-17.6549, 0.043, None),
    (4.209, 0.262, (1.634, 23.8)),
    (1.33807, 0.827, None),  # 5
    (-1.15626, 0.462, (1.544, 55.9)),
    (-1.16064, 0.073, None),
    (1.90735, 0.848, (1.535, 56.3)),
    (1.74055, 0.6, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.342, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.108487, 1.23667e-02, 5.02354e-02, -4.22649e-02, 7.55568e-02, 0.0, 0.0),
    3: (10.916, 1.25563e-01, -1.68618e-01, 3.35539e-01, -5.01309e-01, -1.99796e-01, 0.0),
    4: (-68.6181, 7.81655e-02, -3.71282e-01, 6.82379e-01, -9.28099e-01, 0.0, 0.0),
    5: (1.39208, -1.66858e-01, 2.9266e-02, -1.12341e-01, 1.12411e-01, 0.0, 0.0),
    6: (-6.63866, -3.91677e-01, 1.06669e-01, -1.50341e-01, 1.25524e-01, 6.54579e-02, -1.049e-04),
    7: (-0.02, -1.67689e-01, 2.93687e-01, -3.05916e-01, 1.95476e-01, 7.81834e-04, 7.84643e-05),
    8: (-17.3669, -1.13032e-01, 7.95613e-02, -2.31699e-02, 8.97848e-04, 0.0, 0.0),
    9: (-2.97618, -1.61659e-01, 6.88713e-02, -2.41566e-02, 6.01285e-03, -1.00775e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8358473B2/table-16")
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
