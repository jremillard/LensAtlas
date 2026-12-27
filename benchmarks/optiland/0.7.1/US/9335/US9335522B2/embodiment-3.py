"""US9335522B2/embodiment-3: miniature camera lens, 6 elements, 3.87 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.87 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.393, 0.503, (1.535, 55.7)),  # 1
    (16.334, 0.05, None),
    (INF, 0.276, None),  # 3: stop
    (-54.911, 0.24, (1.634, 23.8)),
    (7.224, 0.273, None),  # 5
    (-25.85, 0.803, (1.535, 55.7)),
    (-2.046, 0.595, None),
    (-0.743, 0.343, (1.65, 21.4)),
    (-1.355, 0.141, None),
    (2.504, 0.629, (1.53, 55.8)),  # 10
    (53.624, 0.122, None),
    (1.042, 0.476, (1.53, 55.8)),
    (0.925, 0.9, None),
    (INF, 0.35, (1.517, 64.2)),
    (INF, 0.275, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.79736, -9.6578e-03, -7.9311e-03, 5.9158e-04, -7.1778e-03, -4.4324e-03, 0.0, 0.0),
    2: (88.254, -3.063e-02, 7.4552e-03, -5.0894e-02, 2.1919e-02, 3.0319e-06, 0.0, 0.0),
    4: (90.0, -8.4087e-02, 3.2941e-02, -1.0065e-02, -1.2582e-02, 1.7462e-09, 0.0, 0.0),
    5: (-39.522, -6.5298e-02, 3.7858e-02, -2.4432e-02, 2.3526e-02, -1.158e-02, 0.0, 0.0),
    6: (88.434, -5.0923e-02, -4.7298e-02, 6.3969e-02, -1.093e-01, 8.0226e-02, -1.9485e-02, 0.0),
    7: (0.93889, 3.4805e-03, -3.6848e-02, 3.7494e-02, -2.4363e-02, 2.0501e-04, 3.8476e-03, -1.95e-05),
    8: (-1.1311, 1.9229e-01, -2.9442e-01, 2.9458e-01, -2.0314e-01, 7.8692e-02, -1.1908e-02, -4.6125e-07),
    9: (-1.0052, -1.2061e-02, 1.124e-02, -1.284e-02, 7.793e-03, -2.0656e-03, 2.4669e-04, 0.0),
    10: (-9.3512, 4.5086e-02, -1.3185e-02, 4.3176e-04, 1.4548e-04, -1.6337e-05, 3.9289e-07, 0.0),
    11: (90.0, 1.0435e-01, -3.5474e-02, 4.7123e-03, -1.5125e-04, -2.1565e-05, 1.4188e-06, 0.0),
    12: (-3.4763, -6.8856e-03, -1.4837e-02, 2.8711e-03, 1.8286e-04, -9.1415e-05, 8.2404e-06, -2.3899e-07),
    13: (-3.0784, -5.6415e-03, -1.3557e-02, 4.4989e-03, -6.9336e-04, 5.8328e-05, -2.595e-06, 4.7262e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9335522B2/embodiment-3")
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
