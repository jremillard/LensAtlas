"""US10948690B2/embodiment-8: miniature camera lens, 5 elements, 8.49 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.49 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.498, None),  # 1: stop
    (1.934, 1.091, (1.534, 55.9)),
    (-2.805, 0.049, None),
    (-2.372, 0.894, (1.633, 23.4)),
    (-3.724, 0.133, None),  # 5
    (-4.328, 0.221, (1.544, 56)),
    (4.152, 0.008, None),
    (INF, 0.353, None),
    (-100.0, 0.2, (1.544, 56)),
    (8.671, 2.302, None),  # 10
    (-2.567, 1.35, (1.566, 37.4)),
    (-4.573, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.138, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.091897, -4.1593e-03, 2.8079e-03, -9.0657e-03, 7.8636e-03, -3.977e-03, 6.2903e-04, 1.8569e-05, 0.0, 0.0),
    3: (-6.978, 1.0928e-01, -1.8699e-01, 1.8472e-01, -1.0438e-01, 2.8456e-02, -6.9792e-04, -8.7423e-04, 0.0, 0.0),
    4: (-0.73841, 1.8537e-01, -2.3165e-01, 2.2298e-01, -1.2084e-01, 2.5658e-02, 5.3605e-03, -2.6009e-03, 0.0, 0.0),
    5: (6.9837, 2.3961e-01, -3.3407e-01, 5.1527e-01, -5.2518e-01, 3.5662e-01, -1.6181e-01, 4.8158e-02, 0.0, 0.0),
    6: (9.9577, 1.0023e-01, -2.4732e-01, 6.0577e-01, -7.6807e-01, 4.9244e-01, -1.2329e-01, 1.1716e-02, 0.0, 0.0),
    7: (-90.0, -6.1354e-02, -1.5391e-01, 5.8646e-01, -1.1688e+00, 1.1193e+00, -5.1877e-01, 9.6707e-02, 0.0, 0.0),
    9: (90.0, -1.81e-01, 4.2849e-02, -3.385e-01, 7.1667e-01, -1.2808e+00, 1.1898e+00, -3.9342e-01, 0.0, 0.0),
    10: (30.094, -4.9825e-02, -1.5656e-02, 3.562e-02, -2.065e-01, 3.7225e-01, -2.4948e-01, 6.1511e-02, 0.0, 0.0),
    11: (-3.3381, -5.9898e-02, 8.9068e-02, -1.4183e-01, 1.4425e-01, -9.5053e-02, 4.0235e-02, -1.0597e-02, 1.5827e-03, -1.0168e-04),
    12: (-0.59619, -1.3038e-01, 1.5024e-01, -1.2403e-01, 6.6911e-02, -2.3603e-02, 5.3847e-03, -7.6481e-04, 6.1355e-05, -2.1129e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10948690B2/embodiment-8")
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
