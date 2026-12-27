"""US10663693B2/embodiment-2: miniature camera lens, 7 elements, 4 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.658, 0.455, (1.545, 56.1)),  # 1
    (-109.733, -0.043, None),
    (INF, 0.073, None),  # 3: stop
    (3.608, 0.151, (1.614, 26)),
    (2.493, 0.478, None),  # 5
    (9.424, 0.15, (1.688, 18.7)),
    (4.432, -0.004, None),
    (INF, 0.054, None),
    (8.347, 0.742, (1.544, 56)),
    (-7.358, 0.143, None),  # 10
    (4.913, 0.213, (1.669, 19.5)),
    (3.973, 0.307, None),
    (5.295, 0.569, (1.55, 50)),
    (-1.828, 0.405, None),
    (-2.938, 0.501, (1.534, 55.9)),  # 15
    (1.773, 0.6, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.427, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-2.4331, 3.9829e-03, 4.2048e-03, -5.1689e-02, 8.3866e-02, -8.0263e-02, 3.356e-02, -4.8055e-03, 0.0, 0.0),
    2: (-99.0, -2.0257e-02, 3.5698e-03, -4.7625e-02, 9.9053e-02, -1.1564e-01, 6.5544e-02, -1.3961e-02, 0.0, 0.0),
    4: (0.45575, -8.8326e-02, 8.1467e-02, -2.7353e-01, 6.2608e-01, -7.3451e-01, 4.4254e-01, -1.0239e-01, 0.0, 0.0),
    5: (-1.218, -8.2338e-02, 4.3486e-02, -1.4052e-01, 2.7848e-01, -2.5662e-01, 1.0056e-01, 0.0, 0.0, 0.0),
    6: (-51.756, -8.3139e-02, -4.3619e-02, -2.0416e-01, 7.3233e-01, -1.2241e+00, 9.3477e-01, -2.6986e-01, 0.0, 0.0),
    7: (-73.795, 7.4296e-02, -5.1828e-01, 8.9799e-01, -9.7076e-01, 5.9974e-01, -1.8224e-01, 1.8661e-02, 0.0, 0.0),
    9: (19.005, 2.7181e-02, -3.1687e-01, 4.7436e-01, -3.5182e-01, 1.3234e-01, -1.9355e-02, 0.0, 0.0, 0.0),
    10: (-1.0, -4.2209e-02, -2.7455e-01, 4.2719e-01, -4.0924e-01, 2.5855e-01, -9.5674e-02, 1.5376e-02, 0.0, 0.0),
    11: (8.6427, -1.0163e-01, -3.8392e-01, 5.3812e-01, -3.4097e-01, 1.1571e-01, -1.7304e-02, 3.0825e-04, 0.0, 0.0),
    12: (-36.94, -2.9394e-02, -3.9912e-01, 5.414e-01, -3.4709e-01, 1.1907e-01, -1.8937e-02, 8.6152e-04, 0.0, 0.0),
    13: (-23.993, 7.5633e-02, -6.0194e-02, -1.324e-01, 2.4254e-01, -1.8079e-01, 7.1795e-02, -1.5735e-02, 1.5317e-03, 0.0),
    14: (-20.79, -1.1609e-01, 4.6367e-01, -7.4912e-01, 6.7998e-01, -3.7344e-01, 1.2481e-01, -2.4692e-02, 2.6525e-03, -1.1911e-04),
    15: (-2.5804, -2.8072e-02, -9.7632e-02, 9.795e-02, -5.2094e-02, 1.9935e-02, -5.1704e-03, 8.1833e-04, -7.0279e-05, 2.5029e-06),
    16: (-6.9644, -8.4658e-02, 3.568e-02, -1.0698e-02, 2.2062e-03, -3.3852e-04, 4.2742e-05, -4.4269e-06, 3.0151e-07, -9.0219e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10663693B2/embodiment-2")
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
