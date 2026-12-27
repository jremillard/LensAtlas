"""US8913329B1/embodiment-3: miniature camera lens, 5 elements, 3.25 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.25 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.128, 0.446, (1.544, 55.9)),  # 1
    (-30.806, 0.068, None),
    (INF, 0.233, None),  # 3: stop
    (-4.069, 0.364, (1.544, 55.9)),
    (-3.974, 0.117, None),  # 5
    (11.707, 0.283, (1.65, 21.4)),
    (4.382, 0.199, None),
    (-1.767, 0.791, (1.544, 55.9)),
    (-0.675, 0.162, None),
    (22.188, 0.449, (1.535, 55.7)),  # 10
    (0.91, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.693, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-20.841, 2.2824e-01, -3.7497e-01, 4.1075e-01, -3.0651e-01, 2.2359e-02, 2.6592e-02, 0.0),
    2: (-5.192, -2.5448e-02, 3.0018e-02, -3.1125e-01, 5.1384e-01, -5.3873e-01, 2.4287e-01, 0.0),
    4: (-10.873, 5.3586e-02, -2.0893e-01, 2.1218e-01, -6.864e-01, 8.5507e-01, -4.7358e-01, 0.0),
    5: (18.472, -2.4314e-01, 7.5077e-02, 2.0868e-02, -8.3006e-01, 1.8528e+00, -8.5226e-01, 0.0),
    6: (19.694, -8.48e-01, 9.8361e-01, -3.6464e+00, 6.57e+00, -3.5737e+00, 0.0, 0.0),
    7: (-30.0, -3.3416e-01, -3.953e-01, 2.3288e+00, -5.5349e+00, 7.1043e+00, -4.4549e+00, 1.0429e+00),
    8: (-30.0, -4.8026e-01, 8.3678e-01, -8.573e-01, 3.6383e-01, 2.4293e-01, -2.0951e-01, 0.0),
    9: (-3.1873, -3.7557e-01, 4.8832e-01, -6.0223e-01, 5.7412e-01, -2.3988e-01, 3.4206e-02, 0.0),
    10: (-1.0, -1.594e-01, 1.1165e-01, -6.8175e-02, 2.4378e-02, -4.3567e-03, 3.5739e-04, 0.0),
    11: (-7.3605, -1.4198e-01, 9.4715e-02, -4.822e-02, 1.4521e-02, -2.3596e-03, 1.567e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8913329B1/embodiment-3")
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
