"""US8842379B2/embodiment-6: wide-angle lens, 4 elements, 1.54 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.54 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.048, 0.509, (1.64, 23.3)),  # 1
    (0.634, 0.311, None),
    (INF, 0.005, None),  # 3: stop
    (2.426, 0.69, (1.535, 56.3)),
    (-0.62, 0.128, None),  # 5
    (-0.283, 0.265, (1.64, 23.3)),
    (-0.712, 0.03, None),
    (0.556, 0.6, (1.535, 56.3)),
    (3.552, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),  # 10
    (INF, 0.411, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-5.6462, 6.9622e-01, -7.4138e-01, 1.2733e+00, -8.0836e-01, 4.9308e-02),
    2: (0.36001, 1.6692e-01, -7.957e-02, -9.6382e-01, -4.9709e+01, -2.9597e-11),
    4: (-20.0, -2.9742e-01, -3.0611e-02, -3.1197e+01, 1.494e+02, -9.4633e-11),
    5: (-1.6136, 2.6693e-02, -2.4527e+00, -1.0235e+00, 5.5269e+00, 4.8196e-10),
    6: (-2.7366, -4.5828e-01, 2.391e+00, -3.0424e+00, 7.8932e+00, -9.6186e+00),
    7: (-0.82406, 4.1018e-01, -3.182e-01, 2.5885e+00, -2.151e+00, 1.6941e-02),
    8: (-6.3174, -5.2876e-02, 5.4049e-02, -5.9027e-02, 2.4e-02, -4.2745e-03),
    9: (3.0, -1.3048e-01, 1.2724e-01, -1.0239e-01, 3.4643e-02, -4.8723e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8842379B2/embodiment-6")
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
