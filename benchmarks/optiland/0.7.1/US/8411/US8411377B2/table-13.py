"""US8411377B2/table-13: miniature camera lens, 4 elements, 3.68 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.68 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.062, None),  # 1: stop
    (2.31113, 0.479, (1.544, 55.9)),
    (2.83284, 0.095, None),
    (1.90061, 0.415, (1.544, 55.9)),
    (1.98526, 0.588, None),  # 5
    (30.8642, 1.039, (1.544, 55.9)),
    (-1.23645, 0.08, None),
    (9.0515, 0.644, (1.634, 23.8)),
    (1.60913, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.689, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0260709, -1.44255e-02, 7.9473e-02, 2.53523e-01, -8.97955e-01, 7.02222e-01, 3.32559e-01, -7.53066e-01),
    3: (5.79947, -5.04012e-01, 5.7787e-01, 2.18875e-02, -8.91077e-01, 3.36404e-01, 2.83737e-02, 1.59856e-02),
    4: (-0.95888, -6.83135e-01, 2.73458e-01, 4.46726e-01, -5.33363e-01, -5.43744e-01, -1.5114e-02, 5.55549e-01),
    5: (-2.36126, -2.17306e-01, -1.49932e-01, 3.83983e-01, -1.86991e-01, 4.79017e-02, -2.80918e-01, 2.22999e-01),
    6: (-1.0, -4.79108e-02, 2.2403e-01, -3.69992e-01, 2.29079e-01, -5.29993e-02, -6.16274e-03, 4.97378e-03),
    7: (-0.87253, 5.48451e-02, 5.04545e-02, -1.39713e-01, 9.18406e-02, -2.68798e-03, -2.6473e-02, 9.16118e-03),
    8: (7.79097, -9.46059e-02, -3.97689e-02, 5.41886e-03, 2.06539e-03, 2.07334e-04, 2.45773e-04, -7.09115e-06),
    9: (-4.08006, -1.26397e-01, 3.52907e-02, -7.60679e-03, 1.07684e-03, 1.28284e-05, -3.83889e-05, 5.52726e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8411377B2/table-13")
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
