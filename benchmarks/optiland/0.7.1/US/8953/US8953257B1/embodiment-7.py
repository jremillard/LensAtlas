"""US8953257B1/embodiment-7: miniature camera lens, 5 elements, 3.65 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.65 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.072, None),  # 1: stop
    (2.143, 0.896, (1.544, 55.9)),
    (-6.023, 0.388, None),
    (-1.733, 0.2, (1.65, 21.4)),
    (-20.328, 0.05, None),  # 5
    (11.79, 0.425, (1.544, 55.9)),
    (-2.074, 0.161, None),
    (-0.773, 0.3, (1.65, 21.4)),
    (-0.923, 0.05, None),
    (1.888, 0.98, (1.535, 55.7)),  # 10
    (1.378, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.456, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-9.3996, 9.7147e-02, -1.2759e-01, 1.2436e-01, -2.6461e-01, 3.591e-01, -2.58e-01, 0.0),
    3: (-1.0, -1.3946e-01, 1.948e-02, -1.4808e-01, 1.2578e-01, -2.142e-02, -2.2782e-02, 0.0),
    4: (-0.011644, -2.9747e-01, 3.3028e-01, -2.9853e-01, 2.1324e-01, -9.0155e-02, 1.5174e-02, 0.0),
    5: (20.0, -3.406e-01, 5.1854e-01, -6.6846e-01, 6.0434e-01, -3.7549e-01, 1.048e-01, 0.0),
    6: (-90.0, -1.6735e-01, -6.1962e-02, 8.9029e-02, -8.523e-02, 4.3622e-02, 0.0, 0.0),
    7: (-32.118, -8.6707e-02, -1.2013e-01, 5.9827e-02, 4.8157e-02, -2.9134e-02, 0.0, 0.0),
    8: (-7.5436, -2.1205e-01, 6.3296e-01, -8.4079e-01, 5.0262e-01, -9.1994e-02, -2.035e-02, 0.0),
    9: (-8.4031, -5.5309e-01, 1.2639e+00, -1.4663e+00, 9.2382e-01, -3.0095e-01, 4.1207e-02, 0.0),
    10: (-0.74427, -4.7474e-01, 6.9006e-01, -8.3411e-01, 6.0346e-01, -2.582e-01, 6.1017e-02, -6.0998e-03),
    11: (-9.3362, -2.8891e-02, -5.2235e-03, 4.929e-04, 5.2612e-04, -1.9337e-04, 2.4437e-05, -1.0158e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8953257B1/embodiment-7")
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
