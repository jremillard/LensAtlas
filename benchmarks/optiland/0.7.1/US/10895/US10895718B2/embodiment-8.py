"""US10895718B2/embodiment-8: wide-angle lens, 7 elements, 4.38 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.38 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.51, 0.288, (1.545, 56.1)),  # 1
    (-3.233, 0.434, None),
    (INF, -0.404, None),  # 3: stop
    (1.827, 0.41, (1.544, 56)),
    (2.132, 0.438, None),  # 5
    (13.114, 0.794, (1.545, 56.1)),
    (-3.398, -0.326, None),
    (INF, 0.396, None),
    (36.684, 0.33, (1.669, 19.4)),
    (6.839, 0.618, None),  # 10
    (-3.512, 0.37, (1.584, 28.2)),
    (-9.512, 0.035, None),
    (-6.823, 0.943, (1.544, 56)),
    (-1.307, 0.333, None),
    (4.663, 0.634, (1.534, 55.9)),  # 15
    (1.187, -0.35, None),
    (INF, 1.35, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.281, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-29.86, 2.2643e-02, -1.5243e-03, 3.8907e-03, -1.9232e-03, 5.0064e-04, -5.5102e-05, 0.0, 0.0, 0.0),
    2: (-35.817, 1.0318e-02, 2.6249e-02, -1.4257e-02, 5.8259e-03, -1.0458e-03, 7.6363e-05, 0.0, 0.0, 0.0),
    4: (0.59515, -4.2628e-02, -1.4403e-02, 4.8628e-02, -5.876e-02, 3.3723e-02, -8.183e-03, 0.0, 0.0, 0.0),
    5: (-3.488, -3.7047e-02, 6.7428e-02, -3.8269e-02, -1.0058e-03, 1.6596e-02, -5.7477e-03, 0.0, 0.0, 0.0),
    6: (-30.315, -9.7139e-03, 1.8945e-03, -1.7783e-02, 1.5428e-02, -1.2171e-02, 3.5209e-03, 0.0, 0.0, 0.0),
    7: (-7.3015, -1.6241e-01, 2.5608e-01, -3.3757e-01, 2.5289e-01, -1.101e-01, 2.5287e-02, -2.318e-03, 0.0, 0.0),
    9: (0.0, -1.9867e-01, 3.0396e-01, -3.816e-01, 2.8682e-01, -1.3385e-01, 3.7494e-02, -4.8442e-03, 0.0, 0.0),
    10: (-25.012, -8.9602e-02, 1.0093e-01, -9.2517e-02, 5.0082e-02, -1.6625e-02, 3.2951e-03, -2.9256e-04, 0.0, 0.0),
    11: (1.5393, -8.4782e-02, -1.1184e-02, 5.2289e-02, -1.5962e-02, -1.4408e-02, 1.173e-02, -3.0094e-03, 2.6493e-04, 0.0),
    12: (13.017, -4.8995e-02, -1.0421e-01, 1.4274e-01, -8.503e-02, 2.6081e-02, -3.9078e-03, 2.26e-04, 0.0, 0.0),
    13: (1.6842, 2.8647e-02, -9.8025e-02, 1.2884e-01, -9.1867e-02, 3.9278e-02, -1.0392e-02, 1.6591e-03, -1.4553e-04, 5.3582e-06),
    14: (-4.3965, -1.0339e-01, 1.0532e-01, -6.823e-02, 3.0592e-02, -8.9052e-03, 1.6404e-03, -1.8478e-04, 1.1627e-05, -3.1321e-07),
    15: (-67.414, -3.1728e-02, 3.1546e-06, 1.2358e-03, -1.9976e-04, 1.2905e-05, -1.5717e-07, -2.5153e-08, 1.3575e-09, -2.1791e-11),
    16: (-4.5602, -3.0904e-02, 7.4608e-03, -1.4573e-03, 2.0841e-04, -2.1207e-05, 1.4556e-06, -6.2863e-08, 1.5251e-09, -1.5729e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10895718B2/embodiment-8")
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
