"""US9491348B2/example-10: camera lens, 9 elements, 53.32 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 53.32 / 1.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (-49.894, 2.07, (1.592703, 35.4)),  # 1
    (46.919, 9.46, (1.72916, 54.7)),
    (-55.11, 0.3, None),
    (30.404, 1.0, (1.69895, 30.1)),
    (17.548, 7.84, (1.7433, 49.3)),  # 5
    (138.012, 1.7496, None),
    (-407.029, 1.0, (1.497103, 81.6)),
    (20.338, 8.8007, None),
    (INF, 6.5, None),  # 9: stop
    (48.467, 7.0, (1.882023, 37.2)),  # 10
    (-37.904, 0.1, None),
    (-56.509, 2.0, (1.51823, 59)),
    (34.503, 8.16, None),
    (259.503, 7.0, (1.603111, 60.7)),
    (-16.547, 1.0, (1.75211, 25)),  # 15
    (-176.821, 17.42, None),
    (INF, 2.0, (1.516798, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.12187e-06, -1.70635e-08, 7.96207e-11, -1.27256e-13),
    8: (0.0, -4.53262e-06, 4.07566e-08, -1.83308e-10, 5.86949e-13),
    10: (0.0, 1.21333e-06, 1.39809e-08, -8.43583e-11, 8.95908e-13),
    11: (0.0, 3.76413e-06, 8.19974e-09, -7.11489e-11, 8.61844e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9491348B2/example-10")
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
