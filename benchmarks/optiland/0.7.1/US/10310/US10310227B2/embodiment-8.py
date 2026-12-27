"""US10310227B2/embodiment-8: miniature camera lens, 7 elements, 4.21 mm, f/1.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.21 / 1.49

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.392, None),  # 1: stop
    (2.248, 0.551, (1.545, 56)),
    (8.518, 0.03, None),
    (2.739, 0.23, (1.639, 23.5)),
    (1.586, 0.19, None),  # 5
    (2.985, 0.731, (1.544, 55.9)),
    (-9.601, 0.15, None),
    (INF, 0.253, None),
    (27.984, 0.28, (1.639, 23.5)),
    (22.145, 0.36, None),  # 10
    (-2.584, 0.401, (1.544, 55.9)),
    (-1.536, 0.03, None),
    (5.274, 0.332, (1.639, 23.5)),
    (3.815, 0.403, None),
    (29.487, 0.32, (1.544, 55.9)),  # 15
    (1.79, 0.25, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.519, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0042275, 3.9014e-03, -1.8376e-02, 1.4705e-02, -9.9585e-03, 1.8463e-03, 0.0, 0.0, 0.0, 0.0),
    3: (-2.394, 1.75e-02, 1.0087e-02, -3.5213e-02, 1.6673e-02, -2.2315e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-2.0676, -1.2221e-01, 1.4533e-01, -1.5503e-01, 8.8993e-02, -2.4448e-02, 2.549e-03, 0.0, 0.0, 0.0),
    5: (-0.84062, -1.6701e-01, 1.7783e-01, -1.7608e-01, 1.0435e-01, -3.1058e-02, 3.2878e-03, 0.0, 0.0, 0.0),
    6: (-19.798, 7.2314e-02, -4.0161e-02, 2.8964e-02, -2.1502e-02, 1.2026e-02, -2.6646e-03, 0.0, 0.0, 0.0),
    7: (-1.0, -3.8904e-02, -3.6532e-04, 1.8137e-02, -2.2703e-02, 1.5083e-02, -4.7948e-03, 5.9091e-04, 0.0, 0.0),
    9: (-90.0, -1.3447e-01, 1.5698e-02, -7.8385e-02, 1.5053e-01, -1.1727e-01, 4.2299e-02, -5.7556e-03, 0.0, 0.0),
    10: (-66.764, -9.8906e-02, 9.7399e-04, -4.6454e-02, 6.5391e-02, -2.4554e-02, -6.8052e-03, 6.381e-03, -1.0612e-03, 0.0),
    11: (-4.6428, 1.3999e-02, 2.8659e-01, -9.1227e-01, 1.3621e+00, -1.2549e+00, 7.2913e-01, -2.6057e-01, 5.1617e-02, -4.2624e-03),
    12: (-12.02, -1.1315e-01, 2.7411e-01, -5.2673e-01, 6.2338e-01, -4.5025e-01, 1.933e-01, -4.7333e-02, 6.0343e-03, -3.0826e-04),
    13: (-19.856, 7.9398e-02, -3.3442e-01, 3.9646e-01, -3.3007e-01, 2.0252e-01, -8.7936e-02, 2.3858e-02, -3.4706e-03, 2.0321e-04),
    14: (-1.0912, -7.1374e-02, -2.1044e-02, -9.1022e-03, 3.4655e-02, -2.5364e-02, 8.9214e-03, -1.6623e-03, 1.5711e-04, -5.9203e-06),
    15: (-20.737, -2.8812e-01, 1.7796e-01, -9.6184e-02, 4.3464e-02, -1.2917e-02, 2.3453e-03, -2.497e-04, 1.4205e-05, -3.3095e-07),
    16: (-11.024, -1.3611e-01, 7.9569e-02, -3.1575e-02, 8.6731e-03, -1.667e-03, 2.1916e-04, -1.8738e-05, 9.3416e-07, -2.0408e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310227B2/embodiment-8")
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
