"""US10802251B2/embodiment-6: camera lens, 5 elements, 10.91 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.91 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.688, None),  # 1: stop
    (3.073, 1.271, (1.534, 55.9)),
    (-6.61, 0.145, None),
    (-3.24, 1.716, (1.584, 28.2)),
    (5.574, 0.058, None),  # 5
    (2.123, 0.687, (1.671, 19.5)),
    (2.091, 0.362, None),
    (9.086, 0.452, (1.584, 28.2)),
    (84.896, 0.583, None),
    (3.135, 0.287, (1.671, 19.5)),  # 10
    (3.178, 1.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 3.681, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.69401, -3.5228e-03, -2.4492e-03, 1.5842e-03, -7.7019e-04, 1.6613e-04, -1.6269e-05, 0.0),
    3: (-14.541, 1.9596e-02, -7.515e-03, 4.0347e-03, -1.7559e-03, 3.3109e-04, -2.1976e-05, 0.0),
    4: (-1.6068, 5.7076e-02, -2.3224e-02, 9.125e-03, -2.7178e-03, 4.2832e-04, -2.4358e-05, 0.0),
    5: (-36.472, 7.1259e-02, -4.7029e-02, 1.8229e-02, -1.8488e-03, -9.2657e-04, 1.7405e-04, 0.0),
    6: (-4.3784, 1.51e-02, -2.4599e-02, 7.1604e-03, 1.8421e-03, -1.4839e-03, 1.866e-04, 0.0),
    7: (-1.6103, -8.3161e-02, 4.2412e-02, -1.6372e-02, 2.2954e-03, -3.8524e-04, 1.1311e-04, 0.0),
    8: (22.413, -7.2983e-02, 8.3743e-02, -3.7259e-02, 6.9739e-03, -3.99e-03, 1.676e-03, -2.0285e-04),
    9: (-29.094, -4.6192e-02, 7.8081e-02, -2.1494e-02, -1.1373e-02, 7.7661e-03, -1.6357e-03, 1.2262e-04),
    10: (-6.9576, -6.2879e-02, 5.8846e-02, -3.8665e-02, 1.6441e-02, -4.1971e-03, 5.7467e-04, -3.2686e-05),
    11: (-9.9464, -4.0647e-02, 3.3515e-02, -2.3303e-02, 1.0395e-02, -2.7002e-03, 3.6727e-04, -2.0432e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10802251B2/embodiment-6")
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
