"""US8599498B2/table-4: miniature camera lens, 5 elements, 5.66 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.66 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.213945, 0.999, (1.53, 55.8)),  # 1
    (10.347306, 0.07, None),
    (1.820451, 0.359, (1.633, 23.4)),
    (1.051801, 1.109, None),
    (INF, 0.07, None),  # 5: stop
    (6.617491, 0.628, (1.535, 56.3)),
    (-2.675155, 0.415, None),
    (5.654344, 0.478, (1.633, 23.4)),
    (3.51006, 0.6, None),
    (-3.561431, 1.011, (1.53, 55.8)),  # 10
    (-6.463534, 0.405, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.676, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.365664, -4.84203e-03, -6.06288e-03, 7.25397e-04, 6.81978e-05, -1.72862e-06, 0.0, 0.0),
    2: (22.8398, -3.36296e-03, 9.17259e-03, -6.37005e-03, 2.04943e-03, -2.30263e-04, 0.0, 0.0),
    3: (0.0177365, -6.4141e-02, 8.44817e-02, -4.34774e-02, 8.61614e-03, -9.05963e-04, 0.0, 0.0),
    4: (-0.0911314, -1.24991e-01, 1.03755e-01, -6.86605e-02, -1.40912e-02, -9.40184e-03, 0.0, 0.0),
    6: (-100.0, 2.5771e-02, -2.67081e-01, 7.50552e-01, -1.36344e+00, 8.28063e-01, 0.0, 0.0),
    7: (-1.53416, -1.63657e-01, -3.3423e-02, 1.24733e-01, -1.83911e-01, 3.59911e-02, 0.0, 0.0),
    8: (-100.0, -1.75618e-01, -9.45696e-02, 6.10633e-02, -1.92431e-02, -8.86395e-03, 7.92495e-03, 0.0),
    9: (0.855594, -1.00705e-01, -4.50422e-02, 7.19854e-02, -4.3251e-02, 1.25925e-02, -1.59411e-03, 0.0),
    10: (0.647926, 3.11179e-02, -1.26168e-02, 6.47357e-03, -1.67302e-03, 6.96899e-05, 2.29323e-05, -9.45958e-07),
    11: (6.34296, -8.19822e-02, 1.02585e-02, -1.18246e-03, 2.80278e-04, -1.21854e-05, -6.85169e-06, 4.5656e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8599498B2/table-4")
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
