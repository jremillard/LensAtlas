"""US12422650B2/embodiment-3: miniature camera lens, 5 elements, 2.37 mm, f/2.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.37 / 2.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.074, 1.05, (1.703, 17.7)),  # 1
    (-6.3322, 0.27, None),
    (INF, 0.01, None),  # 3: stop
    (INF, 2.0, (1.82, 32.5)),
    (INF, 0.1, None),  # 5
    (INF, 0.03, None),
    (1.8385, 0.898, (1.544, 56)),
    (-3.1061, -0.24, None),
    (INF, 0.33, None),
    (10.9449, 0.938, (1.686, 18.4)),  # 10
    (1.7771, 0.271, None),
    (9.851, 0.782, (1.544, 56)),
    (-7.3426, 0.09, None),
    (1.0462, 0.32, (1.686, 18.4)),
    (1.084, 0.34, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.49, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    1: (8.10243, 3.0821857e-02, -1.1826878e-01, 7.7199476e-01, -2.6038638e+00, 5.5004778e+00, -6.8524815e+00, 4.6242313e+00, -1.2801142e+00, 0.0, 0.0),
    2: (28.8465, -1.9381584e-02, 1.189897e-01, -1.5662106e+00, 9.9943914e+00, -3.3889233e+01, 6.2382705e+01, -5.792968e+01, 2.0717119e+01, 0.0, 0.0),
    7: (-0.85911, -7.8869193e-03, 1.7794505e-03, -6.4446851e-02, 1.7066787e-01, -3.0773292e-01, 2.9475622e-01, -1.5220913e-01, 3.2820439e-02, 0.0, 0.0),
    8: (3.18711, 2.3741379e-02, 8.8004665e-02, -1.8989793e-02, -2.4620242e-01, 2.6516029e-01, -8.3486213e-02, -1.0145818e-02, 7.2927162e-03, 0.0, 0.0),
    10: (72.3057, -1.1585322e-01, 1.4327133e-01, 1.2559841e-03, -2.3544203e-01, 1.7056414e-01, 4.323795e-02, -7.5592434e-02, 1.8954438e-02, 0.0, 0.0),
    11: (-29.9184, 2.835379e-01, -1.0961027e+00, 2.3083651e+00, -2.8394068e+00, 2.041334e+00, -8.1922702e-01, 1.7462281e-01, -1.8959565e-02, 0.0, 0.0),
    12: (55.2743, -4.0793099e-02, 8.4060159e-01, -3.8369224e+00, 9.4493523e+00, -1.3612183e+01, 1.1943746e+01, -6.3130536e+00, 1.857307e+00, -2.3494451e-01, 0.0),
    13: (0.546838, -6.2513529e-01, 3.3933571e+00, -1.3204649e+01, 3.4746815e+01, -6.1080186e+01, 7.2553653e+01, -5.7301956e+01, 2.8632601e+01, -8.134234e+00, 9.948343e-01),
    14: (-4.528, -2.2638576e-01, 8.9623437e-01, -6.1182514e+00, 1.6109295e+01, -2.3188816e+01, 2.0216758e+01, -1.0655872e+01, 3.0978152e+00, -3.7745122e-01, 0.0),
    15: (-2.25426, 1.1512865e-01, -1.5713332e+00, 3.274205e+00, -3.8054068e+00, 2.9006424e+00, -1.4781704e+00, 4.7713123e-01, -8.6033918e-02, 6.3788905e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 7, 3: 10, 4: 12, 5: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12422650B2/embodiment-3")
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
