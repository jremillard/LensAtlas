"""US10317646B2/embodiment-1: wide-angle lens, 6 elements, 1.61 mm, f/2.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.61 / 2.39

ROWS = [  # radius, thickness, (index, Abbe number)
    (-6.441, 0.254, (1.545, 56.1)),  # 1
    (1.052, 0.247, None),
    (0.854, 0.349, (1.545, 56.1)),
    (1.493, 0.229, None),
    (INF, 0.008, None),  # 5: stop
    (7.178, 0.484, (1.545, 56.1)),
    (-1.152, 0.185, None),
    (8.712, 0.69, (1.545, 56.1)),
    (-0.984, 0.115, None),
    (-0.478, 0.27, (1.66, 20.4)),  # 10
    (-0.789, 0.137, None),
    (1.556, 0.567, (1.544, 56)),
    (1.131, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.287, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-72.762, 1.5042e-01, -9.5882e-02, 6.4636e-02, -2.677e-02, 5.4752e-03, 0.0, 0.0),
    2: (-0.56621, -2.8286e-01, 6.4607e-01, -1.6175e+00, 3.526e+00, -4.5091e+00, 2.4679e+00, 0.0),
    3: (-2.5917, 8.9951e-03, -5.7625e-01, 2.1089e+00, -6.616e+00, 1.3736e+01, 0.0, 0.0),
    4: (-2.7941, 6.8404e-01, -4.7337e+00, 5.14e+01, -2.315e+02, 4.771e+02, 0.0, 0.0),
    6: (-90.0, -1.4519e-01, 2.2194e+00, -2.1146e+01, 9.285e+01, -1.4624e+02, -1.033e+01, 0.0),
    7: (-0.44951, -2.995e-01, -1.1504e+00, 5.8215e+00, -1.9101e+01, 2.2004e+01, 0.0, 0.0),
    8: (3.0, -1.9155e-01, 6.292e-02, -1.1861e+00, 5.6874e+00, -1.4291e+01, 1.163e+01, 0.0),
    9: (-0.36194, 3.413e-01, -2.7653e+00, 1.0527e+01, -2.0496e+01, 1.8455e+01, -5.9493e+00, -8.4397e-02),
    10: (-1.115, 1.6283e+00, -5.7375e+00, 1.7552e+01, -3.4943e+01, 3.5541e+01, -1.3895e+01, 0.0),
    11: (-5.5943, -1.6164e-01, 1.6865e+00, -3.5995e+00, 3.8842e+00, -2.2813e+00, 6.9057e-01, -2.4478e-04),
    12: (-5.5582, -2.1533e-01, 1.2706e-01, -9.8292e-02, 6.3963e-02, -2.2033e-02, 3.7004e-03, 0.0),
    13: (-0.91742, -3.4056e-01, 2.0961e-01, -1.2095e-01, 5.0206e-02, -1.3626e-02, 2.0945e-03, -1.3495e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10317646B2/embodiment-1")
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
