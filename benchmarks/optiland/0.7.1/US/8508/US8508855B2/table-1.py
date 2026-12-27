"""US8508855B2/table-1: camera lens, 6 elements, 1 mm, f/1.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 71.921
STOP = 1  # not given in the patent
EPD = 1 / 1.97

ROWS = [  # radius, thickness, (index, Abbe number)
    (-0.447, 0.234, (1.5101, 56.2)),  # 1: stop
    (9.095, 0.054, None),
    (0.942, 0.221, (1.8, 48)),
    (-0.962, 0.014, None),
    (0.53, 0.147, (1.8, 48)),  # 5
    (0.708, 0.106, None),
    (-0.938, 0.054, (1.8467, 23.8)),
    (0.734, 0.062, None),
    (12.068, 0.17, (1.724, 55.3)),
    (-0.663, 0.108, None),  # 10
    (INF, 0.806, (1.5163, 64.1)),
    (INF, 0.072, None),
    (1.327, 0.18, (1.8061, 40.9)),
    (INF, 0.06, None),
    (INF, 0.108, (1.5163, 64.1)),  # 15
    (INF, -0.002574, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A10
    1: (0.0, 6.04753e+00, -4.78664e+00, -6.07153e+00, 4.48877e-01, 2.01341e+01, 2.03388e+01, 1.34286e+02),
    2: (0.0, 3.71334e+00, 1.83536e-01, -1.2913e+01, -1.05036e+01, 5.31486e+01, 1.2034e+02, -2.7379e+02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8508855B2/table-1")
lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
