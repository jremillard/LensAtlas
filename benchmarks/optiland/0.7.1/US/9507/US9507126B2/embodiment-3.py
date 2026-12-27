"""US9507126B2/embodiment-3: miniature camera lens, 6 elements, 4.12 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.12 / 1.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.191, None),  # 1: stop
    (2.682, 0.642, (1.544, 55.9)),
    (13.145, 0.03, None),
    (2.479, 0.24, (1.639, 23.5)),
    (1.668, 0.387, None),  # 5
    (3.903, 0.76, (1.544, 55.9)),
    (-4.959, 0.586, None),
    (-1.138, 0.3, (1.639, 23.5)),
    (-1.678, 0.03, None),
    (1.982, 0.555, (1.544, 55.9)),  # 10
    (3.049, 0.418, None),
    (2.536, 0.607, (1.535, 55.7)),
    (1.593, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.334, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.57256, 7.905e-04, -2.5117e-02, 2.2228e-02, -2.0287e-02, 6.6982e-03, -9.0366e-04, 0.0),
    3: (-68.551, 2.2402e-02, -1.1486e-01, 8.6564e-02, -3.6662e-02, 8.5785e-03, -9.7086e-04, 0.0),
    4: (-30.998, 1.1899e-01, -3.492e-01, 3.41e-01, -1.7528e-01, 5.1405e-02, -6.8829e-03, 0.0),
    5: (-12.308, 1.4854e-01, -3.3582e-01, 3.4738e-01, -2.0219e-01, 6.5817e-02, -9.0148e-03, 0.0),
    6: (-85.234, 1.1557e-01, -2.1149e-01, 2.0018e-01, -1.3509e-01, 4.8501e-02, -6.5029e-03, 0.0),
    7: (-64.582, -1.0701e-01, 9.1859e-02, -1.2241e-01, 9.6575e-02, -4.656e-02, 1.2717e-02, -1.5139e-03),
    8: (-1.1157, 1.6599e-01, -2.1342e-01, 1.9667e-01, -9.0947e-02, 2.0693e-02, -1.8289e-03, 0.0),
    9: (-8.3533, -1.1481e-01, 4.4825e-02, 8.2097e-03, -1.6638e-03, -3.0383e-03, 8.4999e-04, 0.0),
    10: (-2.3683, -4.4703e-02, -1.3182e-02, 3.2982e-03, 1.0917e-03, -1.119e-03, 1.6855e-04, 0.0),
    11: (-37.048, 1.3805e-01, -1.5317e-01, 7.7835e-02, -2.5272e-02, 4.504e-03, -3.2067e-04, 0.0),
    12: (-0.911, -2.0531e-01, 8.5004e-02, -2.9409e-02, 2.493e-03, 1.5835e-03, -4.1257e-04, 2.8465e-05),
    13: (-0.74687, -2.0796e-01, 9.4618e-02, -3.6829e-02, 9.4127e-03, -1.4235e-03, 1.1434e-04, -3.7493e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9507126B2/embodiment-3")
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
