"""US9835822B2/embodiment-11: miniature camera lens, 8 elements, 8.5 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.5 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.941, None),  # 1: stop
    (3.94, 1.372, (1.544, 55.9)),
    (-159.104, 0.085, None),
    (-30.053, 0.35, (1.639, 23.5)),
    (-86.207, 0.035, None),  # 5
    (4.758, 0.454, (1.632, 23.4)),
    (3.282, 0.65, None),
    (19.021, 0.403, (1.64, 23.3)),
    (16.176, 0.286, None),
    (25.289, 1.679, (1.544, 55.9)),  # 10
    (-29.045, 0.407, None),
    (-4.945, 0.488, (1.639, 23.5)),
    (-7.966, 0.051, None),
    (4.92, 1.346, (1.544, 55.9)),
    (8.744, 0.6, None),  # 15
    (5.758, 1.305, (1.544, 55.9)),
    (3.2, 0.85, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.306, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.12865, -3.4761e-04, -2.5199e-04, 1.7461e-04, -4.9841e-05, 6.7992e-06, -3.6949e-07, 0.0),
    3: (50.0, -1.2266e-02, 6.5425e-03, -1.799e-03, 2.824e-04, -2.3274e-05, 7.5019e-07, 0.0),
    4: (-90.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (90.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-22.504, -1.484e-02, 7.3482e-03, -1.8865e-03, 2.8085e-04, -2.2536e-05, 7.7267e-07, 0.0),
    7: (-14.212, 1.0221e-02, -4.2282e-03, 1.7683e-03, -4.1315e-04, 4.7678e-05, -2.0558e-06, 0.0),
    8: (26.616, -9.8752e-04, -1.7469e-04, 8.2742e-05, -3.9896e-05, 3.1285e-06, -6.7955e-08, 0.0),
    9: (29.627, 7.2552e-04, -3.1698e-04, -1.1546e-05, -1.0942e-06, 9.1424e-07, 0.0, 0.0),
    10: (-28.713, -3.2784e-03, -2.9428e-04, -1.5126e-05, 7.0476e-06, 7.1799e-07, 0.0, 0.0),
    11: (67.529, -1.3704e-02, 2.3327e-03, -3.9459e-04, -8.9049e-05, 4.5113e-05, -6.0673e-06, 2.6922e-07),
    12: (0.74491, -4.2131e-03, 4.2125e-03, -1.5529e-03, 2.9528e-04, -2.5309e-05, 6.9653e-07, 0.0),
    13: (-5.4044, -1.4501e-02, 4.8408e-03, -1.1139e-03, 1.5855e-04, -1.1892e-05, 3.5594e-07, 0.0),
    14: (-14.434, -4.8537e-03, 8.0475e-04, -3.081e-04, 3.6146e-05, -2.6803e-06, 9.5162e-08, 0.0),
    15: (-36.876, -1.5739e-03, 3.0754e-04, -1.0049e-04, 8.1661e-06, -2.5306e-07, 2.5346e-09, 0.0),
    16: (-0.66676, -3.3474e-02, 3.4348e-03, -2.1322e-04, 9.9226e-06, -3.3485e-07, 6.8565e-09, -6.1344e-11),
    17: (-0.96814, -2.6279e-02, 3.0112e-03, -2.7412e-04, 1.6683e-05, -6.16e-07, 1.2309e-08, -1.0117e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9835822B2/embodiment-11")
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
