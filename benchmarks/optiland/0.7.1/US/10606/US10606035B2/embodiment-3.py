"""US10606035B2/embodiment-3: miniature camera lens, 7 elements, 3.93 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.93 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.385, None),  # 1: stop
    (1.831, 0.656, (1.545, 56)),
    (3.321, 0.069, None),
    (2.725, 0.23, (1.671, 19.5)),
    (1.947, 0.157, None),  # 5
    (2.066, 0.464, (1.544, 56)),
    (5.839, 0.022, None),
    (INF, 0.308, None),
    (-200.0, 0.331, (1.671, 19.5)),
    (9.942, 0.103, None),  # 10
    (-4.251, 0.439, (1.544, 56)),
    (-1.631, 0.05, None),
    (4.561, 0.342, (1.671, 19.5)),
    (3.517, 0.385, None),
    (2.22, 0.36, (1.544, 56)),  # 15
    (1.184, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.357, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.16163, -4.0064e-03, 4.9611e-03, -2.8885e-02, 3.0769e-02, -2.1166e-02, 4.5109e-03, 0.0, 0.0, 0.0),
    3: (-2.0738, -5.1562e-02, -7.4285e-02, 7.7688e-02, -3.4539e-02, 5.3315e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-28.201, 1.5588e-02, -1.8317e-01, 3.0353e-01, -2.1953e-01, 8.8189e-02, -1.5311e-02, 0.0, 0.0, 0.0),
    5: (-11.493, 7.7222e-03, -7.3507e-02, 1.8107e-01, -1.2866e-01, 3.6529e-02, 1.378e-03, 0.0, 0.0, 0.0),
    6: (-9.3281, 4.9275e-02, -1.0971e-01, 1.1549e-01, -8.9566e-02, 2.0915e-02, 7.3782e-03, 0.0, 0.0, 0.0),
    7: (9.7527, -3.1363e-02, -2.5699e-02, -1.0024e-02, -1.4398e-02, 1.0149e-02, 0.0, 0.0, 0.0, 0.0),
    9: (79.638, -1.789e-01, 8.5434e-02, -2.3749e-01, 3.0298e-01, -1.3981e-01, -7.1273e-03, 1.5042e-02, 0.0, 0.0),
    10: (53.352, -3.4223e-01, 9.402e-01, -2.0272e+00, 2.2808e+00, -1.3712e+00, 4.1306e-01, -4.8394e-02, 0.0, 0.0),
    11: (9.012, -2.6215e-01, 1.4875e+00, -3.0293e+00, 3.205e+00, -1.8613e+00, 5.5797e-01, -6.7223e-02, 0.0, 0.0),
    12: (-1.5865, 1.6853e-01, -2.9006e-01, 3.9149e-01, -3.5355e-01, 1.877e-01, -5.1124e-02, 5.4433e-03, 0.0, 0.0),
    13: (1.2182, 2.3436e-01, -6.2355e-01, 7.3043e-01, -5.9388e-01, 3.2195e-01, -1.1327e-01, 2.3361e-02, -2.0944e-03, 0.0),
    14: (-6.2708, 7.522e-02, -1.986e-01, 1.4789e-01, -7.0411e-02, 2.0537e-02, -3.1935e-03, 2.0117e-04, 0.0, 0.0),
    15: (-11.859, -3.7524e-01, 2.6902e-01, -2.0915e-01, 1.3967e-01, -5.9221e-02, 1.5325e-02, -2.38e-03, 2.0525e-04, -7.5976e-06),
    16: (-5.2863, -2.4278e-01, 1.8159e-01, -1.154e-01, 5.4021e-02, -1.6841e-02, 3.3678e-03, -4.1595e-04, 2.9004e-05, -8.771e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10606035B2/embodiment-3")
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
