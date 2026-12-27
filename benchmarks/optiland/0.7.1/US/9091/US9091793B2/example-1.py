"""US9091793B2/example-1: miniature camera lens, 3 elements, 2.8 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.8 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.02, None),  # 1: stop
    (1.219, 0.533, (1.5351, 56.1)),
    (270.628, 0.392, None),
    (-1.892, 0.319, (1.5837, 30.1)),
    (1.953, 0.245, None),  # 5
    (0.714, 0.71, (1.5351, 56.1)),
    (1.395, 0.2, None),
    (INF, 0.3, (1.5163, 64.1)),
    (INF, 0.685, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.1, -1.315e-01, 2.795e-01, -1.884e+00, 3.065e+00, -2.5e+00, 0.0, 0.0),
    3: (-0.1, -4.34e-01, 1.093e+00, -8.623e+00, 2.729e+01, -4.05e+01, 1.9e+01, 0.0),
    4: (0.0, -1.528e+00, 5.591e+00, -2.05e+01, 5.542e+01, -7.747e+01, 4.288e+01, 0.0),
    5: (-93.67, -1.865e+00, 6.65e+00, -1.634e+01, 2.848e+01, -2.594e+01, 9.403e+00, 0.0),
    6: (-5.967, -4.018e-01, 2.293e-01, -1.049e-01, 3.73e-02, -5.939e-03, 6.771e-03, -2.685e-03),
    7: (-4.152, -2.748e-01, 1.264e-01, -3.001e-02, -2.374e-02, 1.774e-02, -3.884e-03, -3.969e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9091793B2/example-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
