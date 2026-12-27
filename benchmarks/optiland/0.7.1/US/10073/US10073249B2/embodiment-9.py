"""US10073249B2/embodiment-9: miniature camera lens, 6 elements, 2.81 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.81 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.814, 0.459, (1.544, 56)),  # 1
    (-27.895, 0.253, None),
    (INF, -0.12, None),  # 3: stop
    (1.948, 0.306, (1.544, 56)),
    (3.188, 0.345, None),  # 5
    (280.25, 0.25, (1.53, 55.8)),
    (-6.724, 0.1, None),
    (-2.844, 0.733, (1.544, 56)),
    (-0.958, 0.1, None),
    (-0.772, 0.552, (1.535, 55.8)),  # 10
    (-0.787, 0.03, None),
    (3.294, 0.633, (1.634, 23.8)),
    (0.907, 0.55, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.403, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-21.154, -5.2316e-03, 3.0817e-03, 8.1166e-03, 4.9444e-03, -1.9391e-03, 0.0, 0.0),
    2: (-50.0, 1.133e-02, 3.0045e-02, 1.4515e-02, 3.0274e-02, 9.0698e-05, 0.0, 0.0),
    4: (0.081342, -1.3613e-02, 1.119e-01, -1.8261e-01, 1.8946e-01, 5.1214e-01, -8.4253e-01, 0.0),
    5: (-18.995, 2.4942e-02, -5.4764e-01, 1.986e+00, -5.0755e+00, 6.649e+00, -3.7835e+00, 0.0),
    6: (1.0, -2.9929e-01, 4.3146e-01, -3.4614e+00, 9.0913e+00, -1.4236e+01, 7.866e+00, 0.0),
    7: (1.0, -1.688e-01, 4.0766e-01, -1.0391e+00, 1.5235e+00, -1.3777e+00, 0.0, 0.0),
    8: (-10.469, -9.7654e-02, 1.8878e-01, 8.6735e-02, -3.6152e-01, 2.5437e-01, -6.4012e-02, 0.0),
    9: (-3.5893, -5.0592e-01, 1.0589e+00, -1.1024e+00, 4.7527e-01, -5.0299e-02, 0.0, 0.0),
    10: (-1.8846, -3.4496e-01, 1.211e+00, -1.7534e+00, 1.4644e+00, -7.885e-01, 2.702e-01, -4.3415e-02),
    11: (-3.5492, -3.9992e-01, 6.5466e-01, -7.8435e-01, 6.0394e-01, -2.6604e-01, 6.0172e-02, -5.2693e-03),
    12: (-5.4824, -2.1583e-01, 6.5615e-02, -1.5258e-02, 2.3006e-03, -8.8148e-04, 1.8622e-04, 2.9262e-05),
    13: (-4.882, -8.9992e-02, 3.4387e-02, -9.4753e-03, 1.2478e-03, -2.8093e-05, -1.1218e-05, 1.0432e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073249B2/embodiment-9")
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
