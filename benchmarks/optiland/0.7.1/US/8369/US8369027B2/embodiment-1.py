"""US8369027B2/embodiment-1: miniature camera lens, 5 elements, 3 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3 / 2.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.37086, 0.461, (1.544, 55.9)),  # 1
    (-42.316, 0.002, None),
    (INF, 0.028, None),  # 3: stop
    (55.5115, 0.23, (1.64, 23.3)),
    (6.0897, 0.416, None),  # 5
    (-2.04498, 0.257, (1.64, 23.3)),
    (-10.5483, 0.048, None),
    (-5.2775, 0.719, (1.544, 55.9)),
    (-0.6008, 0.153, None),
    (-2.65305, 0.372, (1.535, 56.3)),  # 10
    (0.97214, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.482, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-6.8433, 2.83655e-01, -4.64186e-01, 2.14773e-01, -8.78783e-02, -8.94184e-01, 1.03756e+00, 0.0),
    2: (-99.0, -4.82434e-01, 1.37888e+00, -2.51317e+00, 2.51184e+00, -1.96875e+00, 1.49388e+00, -5.98275e-03),
    4: (99.0, -3.63746e-01, 2.02144e+00, -3.80292e+00, 3.96236e+00, 1.41467e+00, -4.51671e+00, 3.60791e-08),
    5: (45.2277, 2.47545e-03, 8.80386e-02, 1.0616e+00, -2.97885e+00, 3.43937e+00, -1.14527e+00, 3.08911e-08),
    6: (6.27428, -2.43249e-01, -6.34867e-01, 4.43834e-01, 2.81205e+00, -1.91108e+00, -6.67705e-03, 3.18903e-08),
    7: (-50.0, -4.20534e-01, 3.75802e-01, -5.53883e-01, 1.06677e+00, -5.57289e-01, -1.0992e-02, 0.0),
    8: (-15.5945, -4.70621e-01, 1.04475e+00, -1.21106e+00, 1.09751e+00, -6.77397e-01, 2.26782e-01, -4.43605e-02),
    9: (-2.89589, -3.91458e-01, 4.6881e-01, -4.02764e-01, 4.27445e-01, -2.17134e-01, 3.00043e-02, 7.54561e-04),
    10: (0.0, 3.72311e-03, -4.28023e-04, 3.28592e-02, -4.5165e-02, 2.98118e-02, -9.74469e-03, 1.29684e-03),
    11: (-9.94146, -1.60432e-01, 1.19515e-01, -7.08371e-02, 2.58514e-02, -5.3395e-03, 4.69273e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8369027B2/embodiment-1")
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
