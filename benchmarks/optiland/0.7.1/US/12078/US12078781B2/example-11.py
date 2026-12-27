"""US12078781B2/example-11: camera lens, 9 elements, 30.9 mm, f/3.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 30.9 / 3.62

ROWS = [  # radius, thickness, (index, Abbe number)
    (-29.0022, 1.5, (1.72903, 54.04)),  # 1
    (16.6738, 2.53, None),
    (17.0996, 2.75, (1.86966, 20.02)),
    (-66.3155, 3.17, None),
    (INF, 4.2, None),  # 5: stop
    (-13.1791, 3.0, (1.85135, 40.1)),
    (-11.8426, 0.51, None),
    (-22.7961, 1.0, (2.00272, 19.32)),
    (42.966, 5.95, (1.4139, 100.82)),
    (-11.0, 0.1, None),  # 10
    (1204.0439, 4.36, (1.755, 52.32)),
    (-14.9999, 1.5, None),
    (40.334, 2.28, (2.0509, 26.94)),
    (14.9999, 14.32, None),
    (-496.9044, 1.11, (1.8515, 40.78)),  # 15
    (17.4486, 5.53, (1.95906, 17.47)),
    (337.4772, 18.39, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, -0.004648, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 7.9009414e-04, -3.321594e-05, 1.272599e-06, -3.8569418e-08, 7.7202591e-10, -8.7011268e-12, 4.1291232e-14),
    2: (0.0, 7.5148841e-04, -2.7142729e-05, 6.2505233e-07, -2.4967885e-09, -4.11776e-10, 1.2470919e-11, -1.1709218e-13),
    6: (0.0, -1.401631e-04, -3.1693013e-06, 4.183259e-07, -1.5131492e-08, 9.6502373e-11, 8.0924527e-12, -1.6545061e-13),
    7: (0.0, 1.7845923e-04, -1.6139836e-07, 1.5215469e-07, -2.2012549e-09, -7.1359385e-11, 3.3621663e-12, -3.926098e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12078781B2/example-11")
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
