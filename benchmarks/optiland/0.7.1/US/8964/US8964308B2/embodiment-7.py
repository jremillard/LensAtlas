"""US8964308B2/embodiment-7: miniature camera lens, 5 elements, 3.75 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.75 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.031, None),  # 1: stop
    (3.424, 0.619, (1.544, 55.9)),
    (-2.976, 0.217, None),
    (-8.277, 0.23, (1.64, 23.3)),
    (5.404, 0.379, None),  # 5
    (-18.731, 0.452, (1.544, 55.9)),
    (-2.224, 0.415, None),
    (-0.801, 0.34, (1.64, 23.3)),
    (-1.152, 0.089, None),
    (1.569, 1.051, (1.544, 55.9)),  # 10
    (1.319, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.359, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-6.1913, -4.2494e-02, -5.5489e-02, 2.7583e-03, -6.826e-02, 6.9128e-02, -6.004e-02, 0.0),
    3: (-19.37, -1.643e-01, 5.759e-02, -2.9122e-02, -5.0334e-02, 2.7865e-02, -7.128e-03, 0.0),
    4: (2.8254, -7.8104e-02, 1.21e-01, 1.8554e-02, -1.1059e-01, 4.1729e-02, 4.1112e-03, 0.0),
    5: (-63.507, -3.1518e-02, -1.0831e-02, 1.7188e-01, -2.4352e-01, 1.5472e-01, -4.5978e-02, 0.0),
    6: (3.0, -1.1426e-01, -6.7617e-02, -4.336e-03, 1.5973e-02, 1.9763e-02, 5.9987e-02, -4.7271e-02),
    7: (1.3861, -4.3169e-02, -4.8594e-02, 1.1998e-02, 2.5989e-02, -3.312e-03, 6.8122e-04, -9.425e-04),
    8: (-3.8793, -6.0973e-02, -2.3102e-02, 1.1995e-01, -4.7757e-02, -7.1984e-03, 2.8829e-03, 6.6064e-04),
    9: (-0.69387, 1.2809e-01, -4.2408e-02, 2.1906e-02, 9.889e-03, -3.0537e-03, -2.5274e-03, 8.0224e-04),
    10: (-12.201, -1.2309e-01, 5.5953e-02, -4.0877e-02, 2.129e-02, -5.8536e-03, 8.2481e-04, -4.8729e-05),
    11: (-5.2857, -5.2254e-02, 2.0984e-02, -8.5601e-03, 2.3446e-03, -3.9493e-04, 3.6309e-05, -1.3944e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8964308B2/embodiment-7")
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
