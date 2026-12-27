"""US9030761B2/embodiment-1: miniature camera lens, 3 elements, 2.91 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.91 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.054, None),  # 1: stop
    (1.805, 0.437, (1.607, 26.6)),
    (3.351, 0.614, None),
    (-1.899, 0.641, (1.514, 56.8)),
    (-1.692, 0.205, None),  # 5
    (0.916, 0.42, (1.535, 55.7)),
    (1.014, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.6, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.1879, -7.4132e-02, 1.4339e+00, -7.6675e+00, 1.8005e+01, -1.4389e+01),
    3: (-0.0068864, 1.0594e-01, -2.4954e-03, 4.0174e-01, -1.3885e+00, 1.1692e+00),
    4: (-0.56265, 6.525e-03, 4.0087e-01, -8.064e-01, 8.8293e-01, -3.5663e-01),
    5: (0.46592, -2.6429e-01, 5.5619e-01, -5.7479e-01, 3.7058e-01, -8.7804e-02),
    6: (-4.4868, 1.4944e-01, -1.5099e-01, 5.5919e-02, -9.1491e-03, 5.4667e-04),
    7: (-1.6414, -8.1503e-03, -5.1567e-02, 2.1324e-02, -3.2691e-03, 1.714e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9030761B2/embodiment-1")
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
