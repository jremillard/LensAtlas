"""US8570667B2/table-1: miniature camera lens, 3 elements, 4.25 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.25 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2, None),  # 1: stop
    (-50.0, 1.334, (1.544, 55.9)),
    (-1.61816, 0.909, None),
    (-0.50063, 0.347, (1.634, 23.8)),
    (-1.01202, 0.099, None),  # 5
    (1.7055, 1.041, (1.535, 56.3)),
    (-15.944, 1.3, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.399, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0, -5.53885e-02, 4.25811e-03, -9.18605e-02, 1.28638e-01, -1.82185e-01, 1.14336e-01, 0.0),
    3: (-0.37304, -2.61929e-02, 3.04015e-03, -1.18004e-02, 1.42707e-02, -7.60596e-03, 8.94358e-04, 2.27494e-04),
    4: (-1.79234, -3.2439e-02, 4.08196e-02, -5.68737e-03, 2.30214e-03, -9.40366e-04, 6.48338e-05, 0.0),
    5: (-2.80736, -1.61897e-02, 1.80374e-02, -5.21758e-03, -1.45671e-04, 6.55019e-04, -1.18596e-04, 0.0),
    6: (-11.8904, 1.48271e-02, -2.47212e-03, -8.28646e-04, 1.28298e-04, -3.11569e-05, 2.43739e-06, 0.0),
    7: (0.0, 4.11411e-02, -4.94024e-03, -4.33412e-04, -1.07182e-04, 4.94059e-05, -3.95685e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8570667B2/table-1")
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
