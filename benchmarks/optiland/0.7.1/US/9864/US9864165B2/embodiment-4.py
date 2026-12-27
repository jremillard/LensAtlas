"""US9864165B2/embodiment-4: miniature camera lens, 5 elements, 5.67 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.67 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.454, None),  # 1: stop
    (1.346, 0.723, (1.535, 55.7)),
    (12.631, 0.2, None),
    (-56.028, 0.3, (1.65, 21.4)),
    (2.601, 0.467, None),  # 5
    (6.2, 0.352, (1.65, 21.4)),
    (-54.235, 0.409, None),
    (-4.023, 0.3, (1.535, 55.7)),
    (-12.539, 0.819, None),
    (-2.529, 0.43, (1.65, 21.4)),  # 10
    (-6.001, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.592, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.2716, 1.5281e-01, -5.4494e-02, 7.5892e-02, -7.4691e-02, 4.0083e-02, -7.4681e-03),
    3: (9.0447, -1.1364e-01, 2.6444e-01, -4.2437e-01, 4.2551e-01, -2.2902e-01, 4.9277e-02),
    4: (-90.0, -1.6509e-01, 5.2215e-01, -8.5278e-01, 9.4207e-01, -6.0447e-01, 1.6157e-01),
    5: (5.7774, -7.5323e-02, 3.2358e-01, -3.0769e-01, 2.5409e-01, -1.2377e-01, 4.9511e-02),
    6: (-90.0, -2.685e-02, 1.3283e-02, 1.6049e-01, -1.1328e-01, 2.006e-02, 0.0),
    7: (-20.005, -1.0276e-01, 5.5707e-02, 8.7292e-02, 1.6893e-02, -1.9632e-02, 0.0),
    8: (-3.7328, -1.0413e-01, -1.6627e-01, 2.7029e-01, -3.8917e-02, -6.7163e-02, 2.4584e-02),
    9: (84.874, 2.7757e-02, -1.2399e-01, 1.9859e-01, -1.2253e-01, 3.2266e-02, -2.9495e-03),
    10: (1.105, -6.1099e-02, 3.2981e-02, -1.3041e-02, 9.5289e-03, -3.6212e-03, 4.4794e-04),
    11: (9.1787, -1.045e-01, 3.834e-02, -1.1911e-02, 2.938e-03, -4.9095e-04, 2.1094e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9864165B2/embodiment-4")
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
