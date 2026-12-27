"""US10310221B2/embodiment-6: wide-angle lens, 4 elements, 1.39 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.39 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (-26.46, 0.55, (1.537, 55.9)),  # 1
    (1.875, 0.922, None),
    (INF, 0.1, None),  # 3: stop
    (1.765, 0.817, (1.537, 55.9)),
    (-1.395, 0.357, None),  # 5
    (-1.046, 0.471, (1.527, 55.7)),
    (-1.045, 0.074, None),
    (1.195, 0.42, (1.619, 23.3)),
    (1.181, 0.3, None),
    (INF, 0.7, (1.51, 64.2)),  # 10
    (INF, 0.262, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-72.668, 2.1975e-01, -2.4431e-01, 1.8195e-01, -1.0751e-01, 3.6727e-02, -5.0906e-03),
    2: (-44.156, 9.8144e-01, -2.3159e+00, 4.2399e+00, -6.018e+00, 4.8819e+00, -1.6126e+00),
    4: (-33.839, 5.3492e-01, -2.9867e+00, 9.3755e+00, -1.9186e+01, 1.6183e+01, 3.234e+00),
    5: (0.54861, 1.8092e-01, -4.8245e-01, -1.3473e-02, 1.5793e-01, 1.7362e-02, 7.4138e-02),
    6: (-0.85087, 9.1549e-01, -1.6999e+00, 3.0342e+00, -5.0798e+00, 5.3801e+00, -2.2292e+00),
    7: (-0.62538, 1.5426e-01, -1.9343e-02, 1.1771e+00, -2.8298e+00, 2.9997e+00, -1.1349e+00),
    8: (-4.4639, -2.4577e-01, -1.2083e-01, 1.0507e-01, -2.1117e-01, 3.2619e-01, -1.3536e-01),
    9: (-0.616, -2.0505e-01, -1.3377e-01, 2.0359e-01, -1.2457e-01, 3.787e-02, -4.9277e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310221B2/embodiment-6")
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
