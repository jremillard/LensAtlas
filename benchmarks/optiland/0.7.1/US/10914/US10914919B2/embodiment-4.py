"""US10914919B2/embodiment-4: miniature camera lens, 7 elements, 5.31 mm, f/1.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.31 / 1.54

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.885, 1.425, (1.545, 56.1)),  # 1
    (-9.966, -0.001, None),
    (INF, 0.14, None),  # 3: stop
    (5.257, 0.16, (1.669, 19.5)),
    (2.491, 0.165, None),  # 5
    (5.354, 0.2, (1.639, 23.5)),
    (2.362, 0.319, None),
    (INF, 0.2, None),
    (6.688, 0.198, (1.639, 23.5)),
    (159.25, 0.262, None),  # 10
    (-4.799, 0.306, (1.688, 18.7)),
    (-5.88, 0.469, None),
    (1.268, 0.255, (1.544, 55.9)),
    (1.185, 0.668, None),
    (-3.119, 0.376, (1.688, 18.7)),  # 15
    (-13.126, 0.2, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.089, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.27037, -8.9773e-04, 6.2665e-03, -4.4601e-03, 1.8334e-03, -2.8697e-04, 0.0, 0.0),
    2: (-25.456, 1.1002e-02, 2.8702e-02, -3.531e-02, 1.8249e-02, -4.6269e-03, 4.6848e-04, 0.0),
    4: (-47.271, -1.5709e-01, 3.6427e-01, -4.1191e-01, 2.589e-01, -8.3576e-02, 1.0906e-02, 0.0),
    5: (-13.116, -1.2757e-01, 3.7148e-01, -3.4646e-01, 1.574e-01, -1.7697e-02, -9.308e-13, 0.0),
    6: (5.4184, -3.6413e-02, 1.0853e-01, -4.396e-02, -3.9287e-02, 4.4103e-02, -9.2285e-03, 0.0),
    7: (2.4405, -3.9258e-02, 3.6726e-03, 2.0738e-02, -6.7934e-02, 4.4451e-02, -1.2369e-02, -1.6372e-13),
    9: (-3.8499, -5.0876e-02, -8.8648e-02, -3.3123e-02, 1.2485e-01, -1.7624e-01, 1.3982e-01, -4.3086e-02),
    10: (-82.589, 1.8959e-02, -1.766e-01, 2.3047e-01, -2.558e-01, 1.9704e-01, -7.1e-02, 8.7651e-03),
    11: (-86.319, -7.0775e-02, 9.8032e-02, -9.7617e-03, -1.957e-02, 9.2678e-03, -1.4556e-03, 0.0),
    12: (-28.949, -1.1782e-01, 1.3303e-01, -6.5109e-02, 2.8634e-02, -8.4372e-03, 9.2733e-04, 0.0),
    13: (-4.2102, -1.5023e-01, -6.5734e-02, 6.5631e-02, -1.0596e-02, -2.9259e-03, 1.0321e-03, -8.0299e-05),
    14: (-1.9131, -2.1442e-01, 3.7498e-02, 4.4258e-02, -4.517e-02, 1.8717e-02, -3.711e-03, 2.85e-04),
    15: (-26.209, -3.1051e-01, 4.5068e-01, -2.997e-01, 1.0824e-01, -2.2382e-02, 2.5331e-03, -1.2247e-04),
    16: (-90.0, -4.3867e-01, 5.0865e-01, -3.0493e-01, 1.0767e-01, -2.2984e-02, 2.7581e-03, -1.4171e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10914919B2/embodiment-4")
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
