"""US8743480B2/embodiment-6: wide-angle lens, 5 elements, 1.31 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.31 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.568, 0.395, (1.544, 55.9)),  # 1
    (-1.392, 0.213, None),
    (-5.47, 0.25, (1.544, 55.9)),
    (-5.476, 0.03, None),
    (INF, 0.113, None),  # 5: stop
    (2.526, 0.521, (1.544, 55.9)),
    (-0.605, 0.163, None),
    (-0.286, 0.25, (1.634, 23.8)),
    (-0.844, 0.078, None),
    (0.553, 0.478, (1.544, 55.9)),  # 10
    (1.75, 0.25, None),
    (INF, 0.6, (1.517, 64.2)),
    (INF, 0.106, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-13.489, 1.6382e-01, -8.0097e-02, 8.7017e-03, 5.2961e-02, -3.9369e-02, 9.5864e-03, 0.0),
    2: (-17.886, 2.6955e-01, -2.6186e-01, 6.1572e-01, -1.1355e+00, 1.4759e+00, -7.5372e-01, 0.0),
    3: (76.996, 2.8909e-01, -8.0713e+00, 4.7701e+01, -1.5193e+02, 1.8703e+02, 0.0, 0.0),
    4: (31.624, -1.2832e+00, -1.7303e+00, 2.9696e+01, -1.2482e+02, 1.9727e+02, 0.0, 0.0),
    6: (-5.9203, -1.6106e+00, 4.4506e+00, -1.118e+02, 8.5636e+02, -3.3211e+03, 5.7411e+03, 0.0),
    7: (-9.9119, -4.6857e+00, 2.1824e+01, -6.9736e+01, 1.2166e+02, -1.1061e+02, 0.0, 0.0),
    8: (-2.7441, -3.8584e+00, 3.9942e+01, -1.6353e+02, 3.6551e+02, -4.2451e+02, 1.7235e+02, 0.0),
    9: (-0.6256, -1.0027e+00, 1.438e+01, -4.5886e+01, 8.0064e+01, -7.73e+01, 3.1662e+01, 0.0),
    10: (-7.5832, 1.8899e-01, -9.89e-01, 2.1991e+00, -3.1333e+00, 2.4817e+00, -9.7947e-01, 1.5142e-01),
    11: (0.13795, 7.274e-03, -8.0898e-01, 1.8082e+00, -2.3341e+00, 1.6927e+00, -6.4926e-01, 1.0288e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743480B2/embodiment-6")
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
