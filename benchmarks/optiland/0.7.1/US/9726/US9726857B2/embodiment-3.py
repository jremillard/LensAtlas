"""US9726857B2/embodiment-3: miniature camera lens, 6 elements, 5.67 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.67 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.974, 0.344, (1.544, 55.9)),  # 1
    (-27.592, 0.38, None),
    (INF, -0.33, None),  # 3: stop
    (2.107, 0.737, (1.544, 55.9)),
    (-5.262, 0.05, None),  # 5
    (-6.617, 0.604, (1.639, 23.5)),
    (4.726, 0.261, None),
    (-4.599, 0.25, (1.544, 55.9)),
    (9.785, 0.912, None),
    (-7.411, 1.07, (1.544, 55.9)),  # 10
    (-2.059, 0.611, None),
    (29.111, 0.3, (1.544, 55.9)),
    (2.187, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.301, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-79.01, -6.9006e-03, -1.0269e-04, 2.325e-03, 2.5859e-04, -5.5756e-05, 0.0),
    2: (0.91739, -8.0306e-03, 7.3759e-03, 5.912e-04, 5.0612e-04, 2.3478e-04, 0.0),
    4: (-0.14014, 2.0317e-02, 5.9327e-03, -2.0822e-02, 1.8982e-02, -6.3485e-03, 0.0),
    5: (13.679, 6.9432e-02, -1.5595e-01, 2.3155e-01, -1.5381e-01, 3.7747e-02, 0.0),
    6: (-69.708, 4.534e-02, -1.6152e-01, 3.0045e-01, -2.2475e-01, 5.9297e-02, 0.0),
    7: (2.123, 4.3292e-03, 6.0184e-02, -1.9558e-01, 5.0799e-01, -3.0524e-01, 0.0),
    8: (19.204, 8.2676e-02, -2.4804e-02, 4.0809e-02, 2.5453e-01, -1.9722e-01, 0.0),
    9: (77.817, 9.6455e-02, -1.3812e-02, -9.0362e-03, 1.1899e-01, -9.747e-02, 0.0),
    10: (28.897, -1.7245e-02, -3.4418e-02, 1.108e-02, -3.0037e-03, 4.0209e-03, 0.0),
    11: (-0.72997, -5.6433e-04, -4.303e-02, 2.5351e-02, -9.095e-03, 1.6533e-03, 0.0),
    12: (52.877, -1.9217e-01, 3.6571e-02, 1.4e-02, -6.2321e-03, 6.753e-04, 0.0),
    13: (-0.35067, -2.4131e-01, 9.6363e-02, -3.2234e-02, 7.8495e-03, -1.1766e-03, 7.6075e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9726857B2/embodiment-3")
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
