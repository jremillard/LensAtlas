"""US8724235B2/embodiment-4: miniature camera lens, 3 elements, 1.83 mm, f/2.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.83 / 2.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.28982, 0.421, (1.544, 55.9)),  # 1
    (-1.67197, -0.049, None),
    (INF, 0.367, None),  # 3: stop
    (-0.3968, 0.259, (1.64, 23.3)),
    (-0.5471, 0.108, None),  # 5
    (1.41272, 0.504, (1.544, 55.9)),
    (1.19259, 0.2, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.1, None),
    (INF, 0.4, (1.517, 64.2)),  # 10
    (INF, 0.08, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-11.359, 1.71493e-01, -2.61175e+00, 1.06364e+00, -1.47306e+01, -3.64178e+01, -9.78218e-01, -2.02281e+01),
    2: (0.0, -9.43861e-01, 1.74774e-01, -8.86854e+00, 4.21379e+01, -3.67035e-03, -1.34782e-02, -1.09463e-02),
    4: (-2.42717, -2.28375e+00, 9.93835e+00, 7.16172e+01, -3.61008e+02, 2.28085e+02, -3.37781e-03, -7.18286e-02),
    5: (-1.03607, -4.77662e-02, 3.60066e+00, 1.50025e+01, 1.06548e+01, -2.19178e+02, 2.16101e+02, 1.07613e+02),
    6: (-31.8145, -3.34696e-01, 7.65864e-01, -8.25858e-01, 3.65729e-01, 4.37134e-03, -4.30298e-02, 6.04847e-03),
    7: (-14.536, -3.4455e-01, 3.18359e-01, -2.40529e-01, 1.10758e-01, -3.39721e-02, -5.6797e-03, 4.48138e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8724235B2/embodiment-4")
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
