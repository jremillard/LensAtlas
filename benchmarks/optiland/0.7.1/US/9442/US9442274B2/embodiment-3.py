"""US9442274B2/embodiment-3: miniature camera lens, 6 elements, 4 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.245, None),  # 1: stop
    (1.914, 0.75, (1.535, 55.7)),
    (-31.629, 0.131, None),
    (-18.832, 0.22, (1.65, 21.4)),
    (6.919, 0.576, None),  # 5
    (10.614, 0.278, (1.535, 55.7)),
    (-5.371, 0.231, None),
    (-1.111, 0.369, (1.535, 55.7)),
    (-1.573, 0.05, None),
    (-28.67, 0.615, (1.65, 21.4)),  # 10
    (394.393, 0.05, None),
    (1.414, 0.8, (1.535, 55.7)),
    (1.213, 0.6, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.441, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.80473, -3.0266e-02, 2.6216e-02, -9.0351e-02, 8.2186e-02, -3.8137e-02, -2.308e-03, 0.0),
    3: (-1.0, -6.2744e-02, 8.5743e-04, 5.2828e-02, -1.4803e-01, 1.1135e-01, -3.0849e-02, 0.0),
    4: (-1.0, -9.0974e-02, 1.079e-01, 3.1441e-02, -2.1698e-01, 1.8287e-01, -4.7714e-02, 0.0),
    5: (2.9016, -4.0344e-02, 6.9168e-02, 7.0629e-02, -2.0182e-01, 1.5531e-01, -4.4335e-02, 0.0),
    6: (-1.0, -3.3743e-02, -1.2735e-01, 3.3319e-01, -6.2539e-01, 4.698e-01, -1.3206e-01, 5.5536e-03),
    7: (-2.3161, 5.1562e-02, -1.2111e-01, 2.0648e-01, -3.2007e-01, 2.1531e-01, -5.9928e-02, 6.44e-03),
    8: (-4.7199, -7.6226e-02, 1.174e-01, -3.8702e-02, 5.4138e-03, -1.2597e-03, 3.1798e-04, 0.0),
    9: (-1.3152, -3.616e-02, 1.1398e-01, -1.522e-01, 1.3203e-01, -5.7733e-02, 1.1954e-02, -9.3002e-04),
    10: (3.0, 1.9005e-02, -3.1368e-02, 7.8411e-03, -2.7297e-03, 3.3083e-04, -9.8575e-06, 0.0),
    11: (3.0, 1.6354e-02, -2.5889e-02, 8.9632e-03, -2.7074e-03, 6.2009e-04, -8.4845e-05, 4.661e-06),
    12: (-6.1367, -5.5053e-02, -1.4854e-02, 1.191e-02, -2.5305e-03, 2.4035e-04, -9.0266e-06, 2.5281e-08),
    13: (-3.8699, -4.5914e-02, 7.6141e-03, -5.6693e-04, -8.3801e-05, 2.9698e-05, -3.1428e-06, 1.1746e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9442274B2/embodiment-3")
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
