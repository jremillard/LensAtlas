"""US11828910B2/embodiment-3: wide-angle lens, 5 elements, 2.84 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.84 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.058, None),  # 1: stop
    (2.336, 0.836, (1.587, 59.5)),
    (-7.144, 0.082, None),
    (INF, 0.171, None),
    (-74.786, 0.2, (1.686, 18.4)),  # 5
    (13.105, 0.207, None),
    (-2.188, 0.23, (1.634, 23.8)),
    (-99.289, 0.112, None),
    (1.956, 0.598, (1.548, 45.9)),
    (-1.119, 0.117, None),  # 10
    (2.517, 0.347, (1.545, 56)),
    (0.64, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.293, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (-18.47, 7.2867e-02, 5.3055e-01, -5.9582e+00, 2.4537e+01, -4.8919e+01, 3.7985e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -2.1731e-01, -3.2656e-01, 1.1926e+00, -2.2452e+00, 3.2662e+00, -2.104e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -3.8019e-01, -7.8027e-01, 2.2367e-01, 7.2021e+00, -1.184e+01, 5.641e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-81.248, 9.4051e-02, -1.697e+00, 4.5671e+00, -7.3108e+00, 8.9707e+00, -6.9804e+00, 2.3339e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-0.23656, 4.9636e-01, -1.1161e+00, 1.5667e+00, -9.8106e-01, -7.7269e-01, 1.5889e+00, -7.3639e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (99.0, -8.9265e-02, -7.2676e-01, 1.9278e+00, -2.2503e+00, 1.3464e+00, -3.8715e-01, 4.618e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-0.63131, 6.6765e-02, -8.3648e-01, 2.0855e+00, -3.1793e+00, 3.2204e+00, -2.2704e+00, 1.1154e+00, -3.7044e-01, 7.8312e-02, -9.3727e-03, 4.741e-04, 0.0, 0.0),
    10: (-1.043, 1.1835e+00, -3.2787e+00, 7.0433e+00, -9.9792e+00, 9.388e+00, -6.031e+00, 2.6905e+00, -8.3422e-01, 1.7649e-01, -2.431e-02, 1.965e-03, -7.0713e-05, 5.0782e-06),
    11: (-0.0045164, 8.1931e-02, -2.7967e+00, 7.6288e+00, -1.1222e+01, 1.0543e+01, -6.7206e+00, 2.9936e+00, -9.4311e-01, 2.0941e-01, -3.2068e-02, 3.2234e-03, -1.9132e-04, 7.103e-08),
    12: (-1.0002, -1.2883e+00, 1.7428e+00, -1.8735e+00, 1.5596e+00, -9.9525e-01, 4.7639e-01, -1.6634e-01, 4.0964e-02, -6.7737e-03, 6.8441e-04, -3.2306e-05, -3.3435e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11828910B2/embodiment-3")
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
