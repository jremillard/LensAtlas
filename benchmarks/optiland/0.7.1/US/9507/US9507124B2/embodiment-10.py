"""US9507124B2/embodiment-10: wide-angle lens, 4 elements, 0.96 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 0.96 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.229, 0.36, (1.535, 55.7)),  # 1
    (0.864, 0.658, None),
    (INF, 0.05, None),  # 3: stop
    (128.501, 0.555, (1.535, 55.7)),
    (-2.35, 0.166, None),  # 5
    (0.945, 0.968, (1.544, 55.9)),
    (-0.53, 0.03, None),
    (-1.339, 0.23, (1.65, 21.4)),
    (1.815, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.137, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (3.5404, 1.4191e+00, -2.9536e+00, 4.8713e+00, -4.305e+00, 1.488e+00, 0.0, 0.0),
    2: (-0.45008, 3.0543e+00, -4.4701e+00, 2.7637e-01, 6.5816e+01, -1.3649e+02, 0.0, 0.0),
    4: (90.0, -1.0233e+00, 7.5416e+00, -7.3017e+01, 1.0312e+02, 6.2334e+02, -7.0874e+02, 0.0),
    5: (5.9716, -1.2944e+00, 2.9471e-01, 3.4244e+00, -1.2323e+01, 3.9044e+00, -1.7012e+00, 0.0),
    6: (-7.9977, 4.327e-02, -1.2906e-01, -4.8833e-01, 1.2577e+00, -9.1187e-01, 2.5721e-01, 0.0),
    7: (-4.0118, 4.3414e-01, -2.4343e+00, 5.2589e+00, -6.0785e+00, 2.9616e+00, -1.1138e-01, 0.0),
    8: (-0.50552, 1.5736e+00, -9.6931e+00, 2.359e+01, -2.7814e+01, 1.1409e+01, 4.9209e+00, -4.0189e+00),
    9: (-48.328, 7.6222e-01, -4.182e+00, 1.0058e+01, -1.3757e+01, 1.1016e+01, -4.8401e+00, 9.1212e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9507124B2/embodiment-10")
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
