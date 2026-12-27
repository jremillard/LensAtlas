"""US8369027B2/embodiment-4: miniature camera lens, 5 elements, 3.27 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.27 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.03, None),  # 1: stop
    (1.97521, 0.403, (1.543, 56.5)),
    (-3.6051, 0.1, None),
    (-25.0, 0.263, (1.634, 23.8)),
    (6.1718, 0.478, None),  # 5
    (-1.6739, 0.25, (1.583, 30.2)),
    (8.1873, 0.13, None),
    (57.1197, 0.775, (1.543, 56.5)),
    (-0.51831, 0.05, None),
    (7.5758, 0.271, (1.543, 56.5)),  # 10
    (0.58195, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.812, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-17.2305, 1.30523e-01, -6.4299e-01, 1.23378e-01, -3.48763e-01, -8.94099e-01, 1.04242e+00, 0.0),
    3: (-30.8188, -4.38557e-01, 4.18031e-01, -1.1931e+00, 1.66047e+00, -1.97396e+00, 1.49388e+00, -2.15783e-02),
    4: (39.0, -2.36879e-01, 1.20894e+00, -2.25052e+00, 3.09217e+00, 1.41467e+00, -4.51671e+00, 1.3981e-06),
    5: (-5.77705, -9.07114e-02, 4.76609e-01, 2.1679e-02, -8.10168e-01, 3.44439e+00, -1.14527e+00, 1.37237e-06),
    6: (2.76316, -5.10127e-01, -1.79761e-01, 1.47074e+00, 1.63251e+00, -1.91051e+00, -6.67521e-03, 1.37274e-06),
    7: (-38.9341, -7.04396e-01, 7.97928e-01, -6.88474e-01, 8.45855e-01, -4.54501e-01, 4.48958e-02, 0.0),
    8: (1.5, -5.02171e-01, 9.73442e-01, -1.1772e+00, 1.11279e+00, -7.1254e-01, 2.22768e-01, -2.15543e-02),
    9: (-3.65923, -3.85576e-01, 5.24647e-01, -4.30363e-01, 4.01176e-01, -2.27882e-01, 3.4028e-02, 6.48657e-03),
    10: (0.0, -5.315e-02, 6.68137e-03, 2.96752e-02, -4.37037e-02, 2.97681e-02, -1.00171e-02, 1.27368e-03),
    11: (-6.44925, -1.48232e-01, 1.07032e-01, -6.55926e-02, 2.57228e-02, -5.5475e-03, 4.62779e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8369027B2/embodiment-4")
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
