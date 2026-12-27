"""US9395519B2/embodiment-2: miniature camera lens, 6 elements, 4.78 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.78 / 1.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.399, None),  # 1: stop
    (2.089, 0.534, (1.544, 55.9)),
    (2.879, 0.125, None),
    (2.641, 0.498, (1.544, 55.9)),
    (108.327, 0.05, None),  # 5
    (-41.588, 0.307, (1.65, 21.5)),
    (4.672, 0.452, None),
    (8.525, 0.396, (1.639, 23.5)),
    (8.61, 0.585, None),
    (5.925, 1.152, (1.544, 55.9)),  # 10
    (-1.481, 0.14, None),
    (-4.243, 0.492, (1.544, 55.9)),
    (1.359, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.357, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.24189, -1.3585e-02, 1.334e-03, -2.9035e-03, -3.7414e-05, 1.5342e-04, 7.1146e-06, 2.7019e-06),
    3: (-2.8203, -8.2237e-02, 4.8439e-03, 8.9557e-03, 1.9917e-03, -1.528e-03, 7.6787e-06, 6.9219e-06),
    4: (-15.018, -1.667e-02, -1.2793e-01, 1.2202e-01, -3.8992e-02, 2.0959e-03, 8.7312e-06, 1.5208e-07),
    5: (-88.779, -1.314e-01, 1.5366e-01, -1.2304e-01, 4.5735e-02, -7.0274e-03, -1.2364e-05, -2.3904e-05),
    6: (90.0, -5.8722e-02, 2.1826e-01, -2.3697e-01, 9.4868e-02, -4.0783e-03, -5.1825e-03, 7.8428e-04),
    7: (8.6183, 5.5596e-04, 9.9306e-02, -1.5345e-01, 9.4768e-02, -2.4645e-02, 1.2156e-03, 5.2802e-04),
    8: (12.019, -1.2024e-01, 1.3344e-01, -1.8315e-01, 1.838e-01, -1.1444e-01, 3.9469e-02, -5.7245e-03),
    9: (12.315, -1.2415e-01, 9.9722e-02, -1.0513e-01, 8.0817e-02, -3.8688e-02, 1.0683e-02, -1.2742e-03),
    10: (0.67186, -2.2184e-02, 2.2355e-02, -1.89e-02, 7.4009e-03, -2.0625e-03, 3.5969e-04, -2.5866e-05),
    11: (-8.9684, 4.6252e-03, 3.7467e-02, -1.935e-02, 4.1106e-03, -3.9329e-04, 9.3389e-06, 5.3251e-07),
    12: (1.0068, 1.3629e-02, -1.4556e-02, 1.1582e-02, -3.5636e-03, 5.6019e-04, -4.5472e-05, 1.5154e-06),
    13: (-8.2715, -2.766e-02, 4.3893e-03, -9.5287e-05, -1.5529e-04, 3.2251e-05, -2.5503e-06, 7.1544e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9395519B2/embodiment-2")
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
