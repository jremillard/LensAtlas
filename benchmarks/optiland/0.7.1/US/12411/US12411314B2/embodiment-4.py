"""US12411314B2/embodiment-4: telephoto lens, 4 elements, 11.94 mm, f/3.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 11.94 / 3.49

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.585, None),  # 1
    (2.777, 1.7, (1.545, 56.1)),
    (100.0, 0.152, None),
    (-20.421, 0.85, (1.639, 23.5)),
    (4.212, 0.276, None),  # 5
    (INF, 0.95, None),  # 6: stop
    (6.739, 1.0, (1.66, 20.4)),
    (18.45, 0.124, None),
    (INF, 0.04, None),
    (22.417, 1.1, (1.544, 56)),  # 10
    (6.45, 4.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.743, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.010155, -4.2149e-04, 8.2866e-04, -5.0741e-04, 2.0773e-04, -4.0512e-05, 3.3008e-06, 0.0),
    3: (0.0, -4.3861e-03, 2.852e-02, -3.2182e-02, 1.9758e-02, -5.958e-03, 6.1526e-04, 2.8596e-05),
    4: (0.0, -3.2648e-03, 3.1388e-02, -4.1086e-02, 2.8984e-02, -1.0796e-02, 1.8417e-03, -8.7147e-05),
    5: (3.6119, 3.3447e-03, 7.2585e-03, -1.0987e-02, 4.0046e-03, 5.0493e-03, -5.2013e-03, 1.3824e-03),
    7: (0.0, 1.5841e-02, 6.4878e-03, -2.024e-02, 2.8532e-02, -2.1695e-02, 8.5801e-03, -1.3952e-03),
    8: (0.0, 1.4738e-02, 4.1595e-02, -1.2282e-01, 1.8798e-01, -1.5332e-01, 6.3946e-02, -1.0775e-02),
    10: (0.0, -3.1808e-02, 5.33e-02, -1.5419e-01, 2.3312e-01, -1.884e-01, 7.765e-02, -1.2861e-02),
    11: (0.0, -3.0431e-02, 1.6877e-02, -3.3516e-02, 4.172e-02, -2.871e-02, 1.0162e-02, -1.4456e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12411314B2/embodiment-4")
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
