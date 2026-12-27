"""US8089698B1/embodiment-5: wide-angle lens, 4 elements, 0.71 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.71 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.1128, 0.93, (1.53, 55.8)),  # 1
    (0.69107, 1.582, None),
    (2.31538, 1.992, (1.65, 21.4)),
    (13.0222, 0.35, None),
    (INF, 0.092, None),  # 5: stop
    (3.7539, 0.934, (1.514, 56.8)),
    (-5.1895, 0.157, None),
    (2.50629, 1.165, (1.514, 56.8)),
    (-1.15382, 0.401, None),
    (INF, 0.4, (1.517, 64.2)),  # 10
    (INF, 0.403, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-17.8387, -1.29046e-03, 2.71881e-05, 3.46633e-07, -1.30291e-08),
    2: (-0.913344, -5.25002e-02, -3.87011e-03, 1.34614e-03, -5.68714e-04),
    3: (-0.971656, 4.16563e-03, 4.22049e-03, -7.24911e-05, 3.51896e-05),
    4: (-1.0, 7.3323e-02, -6.4645e-03, -1.60199e-03, 1.55698e-02),
    6: (1.7456, -2.93881e-03, 1.35619e-02, -1.13457e-02, 3.62561e-03),
    7: (-1.0, -1.44845e-01, -3.47571e-02, 6.01209e-02, -1.15071e-02),
    8: (-1.0, -1.71334e-01, 9.30001e-02, -1.04509e-01, 2.27174e-02),
    9: (-0.558748, 2.08024e-01, -2.4951e-02, -2.93697e-02, 9.77848e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8089698B1/embodiment-5")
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
