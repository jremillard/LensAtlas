"""US8817385B2/embodiment-9: miniature camera lens, 5 elements, 3.48 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.48 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.479, 0.472, (1.544, 55.9)),  # 1
    (-89.285, 0.049, None),
    (INF, 0.097, None),  # 3: stop
    (3.464, 0.24, (1.65, 21.4)),
    (1.601, 0.235, None),  # 5
    (75.536, 0.598, (1.544, 55.9)),
    (-0.916, 0.1, None),
    (-0.677, 0.288, (1.64, 23.3)),
    (-1.086, 0.227, None),
    (-4.991, 0.994, (1.535, 56.3)),  # 10
    (2.439, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.302, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.58411, -5.0848e-02, 1.1588e-01, -6.1228e-01, 1.2597e+00, -1.3152e+00, 4.1368e-01, 0.0),
    2: (-30.0, -9.2156e-02, 1.3583e-01, 6.5659e-03, -3.4733e-01, -1.9133e-01, 5.8998e-01, 0.0),
    4: (-1.0, -3.0263e-01, 6.2786e-01, -8.1639e-01, 5.7992e-01, -9.4236e-01, 6.8643e-01, 0.0),
    5: (-0.89776, -2.4433e-01, 6.6186e-01, -5.6728e-01, -9.7282e-03, 4.5304e-01, -2.0943e-01, 0.0),
    6: (-30.0, -1.1386e-01, 5.6414e-02, 4.7084e-01, -2.6291e-01, -1.4649e+00, 3.1063e+00, -1.7786e+00),
    7: (-0.19757, 4.7703e-01, -5.6435e-02, -9.6119e-02, 1.0773e-01, -6.0098e-01, 1.2384e-01, 3.5984e-01),
    8: (-2.1876, 5.6215e-01, -6.5062e-01, 5.9303e-01, -8.3119e-01, 2.8397e-01, 2.6592e-01, -4.3133e-01),
    9: (-1.2172, 3.3979e-01, -3.8666e-01, 1.7814e-01, 5.2959e-02, -9.7971e-02, -4.977e-02, 5.3655e-02),
    10: (-1.2115, -3.3789e-01, 1.0374e-01, -8.1606e-02, -5.1949e-02, 2.7827e-02, -1.088e-02, 6.7402e-03),
    11: (-12.184, -1.0711e-01, 5.252e-02, -2.559e-02, 6.7053e-03, -8.7862e-04, 2.7541e-05, 5.3569e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8817385B2/embodiment-9")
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
