"""US10036873B2/embodiment-7: wide-angle lens, 6 elements, 2.89 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.89 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (57.011, 0.535, (1.544, 55.9)),  # 1
    (-2.536, 0.05, None),
    (1.422, 0.25, (1.639, 23.5)),
    (0.939, 0.181, None),
    (INF, 0.096, None),  # 5: stop
    (8.983, 0.526, (1.544, 55.9)),
    (-1.35, 0.03, None),
    (8.466, 0.27, (1.639, 23.5)),
    (2.528, 0.166, None),
    (INF, 0.396, None),  # 10
    (-1.877, 0.698, (1.544, 55.9)),
    (-0.654, 0.04, None),
    (-98.696, 0.404, (1.535, 55.8)),
    (0.764, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.15, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-63.058, 2.4474e-02, -1.9979e-02, 1.3937e-02, -4.724e-03, 6.319e-04, 0.0, 0.0),
    2: (-51.332, 9.2434e-03, 5.981e-04, 3.0246e-03, -3.1582e-03, 8.1847e-04, 0.0, 0.0),
    3: (-3.8817, 8.9277e-02, -3.5708e-01, 4.2072e-01, -3.8915e-01, 6.1788e-02, 0.0, 0.0),
    4: (-3.9585, 5.3496e-02, 1.6759e-01, -8.7486e-01, 1.2297e+00, 0.0, 0.0, 0.0),
    6: (40.546, -5.0979e-02, -7.4311e-02, 2.3292e-01, -4.414e-01, 2.8832e-02, 6.4804e-01, 0.0),
    7: (-1.3244, -8.7629e-02, 9.7734e-02, -4.9372e-01, 4.5088e-01, -2.4922e-02, -3.2202e-01, 0.0),
    8: (-9.9323, -1.7236e-01, 4.8997e-01, -1.1298e+00, 1.4829e+00, -9.7207e-01, 2.2093e-01, 0.0),
    9: (-50.0, 1.5119e-01, -5.2994e-01, 1.349e+00, -2.2878e+00, 2.3521e+00, -1.301e+00, 2.9556e-01),
    11: (-1.8679, -2.7206e-01, 9.1578e-01, -2.783e+00, 4.9859e+00, -4.9777e+00, 2.6257e+00, -5.6711e-01),
    12: (-4.1819, -5.2959e-01, 1.049e+00, -1.5237e+00, 1.321e+00, -5.9978e-01, 1.3153e-01, -1.0753e-02),
    13: (63.498, -1.7707e-01, 1.0879e-01, -4.6882e-02, 1.7023e-02, -4.1071e-03, 5.3789e-04, -2.8872e-05),
    14: (-5.9454, -1.4606e-01, 9.636e-02, -4.6474e-02, 1.4098e-02, -2.7063e-03, 2.9816e-04, -1.4019e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10036873B2/embodiment-7")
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
