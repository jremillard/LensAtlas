"""US9001435B2/embodiment-5: miniature camera lens, 5 elements, 3.79 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.79 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.376, None),  # 1: stop
    (1.367, 0.597, (1.535, 55.7)),
    (-18.828, 0.03, None),
    (116.438, 0.22, (1.639, 23.5)),
    (3.079, 0.511, None),  # 5
    (-5.811, 0.335, (1.639, 23.5)),
    (-9.103, 0.379, None),
    (14.801, 0.337, (1.639, 23.5)),
    (21.959, 0.198, None),
    (1.971, 0.817, (1.535, 55.7)),  # 10
    (1.394, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.251, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.18917, -2.6097e-02, 1.2699e-01, -3.7024e-01, 5.4628e-01, -3.8745e-01, 8.2517e-02, 0.0),
    3: (-1.0, 4.641e-02, -2.7167e-01, 1.1666e+00, -2.2716e+00, 2.0035e+00, -6.5254e-01, 0.0),
    4: (-1.0, -2.206e-02, -5.9418e-02, 7.6482e-01, -1.8514e+00, 1.8948e+00, -6.5372e-01, 0.0),
    5: (-8.0702, -8.9664e-03, 1.2916e-01, -7.7226e-02, 8.391e-03, -5.4836e-02, 3.0151e-01, 0.0),
    6: (-11.484, -1.7457e-01, -2.6042e-01, -1.4726e-01, 3.1432e+00, -8.6956e+00, 1.0111e+01, -4.1663e+00),
    7: (3.6598, -1.438e-01, -4.3923e-02, -8.4805e-01, 3.043e+00, -4.5432e+00, 3.2944e+00, -9.0181e-01),
    8: (2.1651, 3.1894e-01, -7.5176e-01, 8.0517e-01, -6.2668e-01, 2.7403e-01, -5.3653e-02, 3.166e-03),
    9: (-29.998, 1.6198e-01, -2.426e-01, 1.3598e-01, -5.9103e-02, 2.0643e-02, -4.1837e-03, 3.293e-04),
    10: (-1.5466, -3.808e-01, 2.5417e-01, -1.0154e-01, 2.6066e-02, -4.1711e-03, 3.7801e-04, -1.4856e-05),
    11: (-4.5032, -1.7311e-01, 1.0904e-01, -5.4546e-02, 1.7596e-02, -3.3626e-03, 3.421e-04, -1.4209e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9001435B2/embodiment-5")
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
