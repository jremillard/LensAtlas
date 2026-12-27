"""US9971130B1/table-1: miniature camera lens, 2 elements, 2.363 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3  # not given in the patent
EPD = 2.363 / 4.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.8197, 0.9361, (1.4925, 59.37)),  # 1
    (-2.9142, -0.0098, None),
    (INF, 0.3112, None),  # 3: stop
    (41.6552, 0.5748, (1.4925, 59.37)),
    (-3.6837, 0.9397, None),  # 5
    (INF, 0.5, (1.5231, 54.49)),
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-6.3084, -4.65e-02, 3.658e-01, -2.2675e+00, 4.7485e+00),
    2: (-9.6766, 1.544e-01, -2.4859e+00, 3.98522e+01, -2.197646e+02),
    4: (10902.9874, 3.358e-01, 2.2129e+00, -2.35445e+01, 7.49136e+01),
    5: (35.6829, 4.285e-01, 2.355e-01, 1.415e+00, -5.681e+00),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9971130B1/table-1")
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
