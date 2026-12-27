"""US12392998B2/example-3: wide-angle lens, 4 elements, 0.584 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 0.584 / 2.88
HALF_FIELD = 58.99

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.24, (1.5168, 64.2)),  # 1
    (INF, 0.2, (1.5229, 50.3)),
    (0.2609, 0.35, None),
    (0.3186, 0.363, (1.5229, 50.3)),
    (INF, 0.3, (1.5168, 64.2)),  # 5
    (INF, 0.147, None),  # 6: stop
    (0.5939, 0.05, (1.63, 24)),
    (0.3208, 0.424, (1.5229, 50.3)),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.3, (1.5168, 64.2)),  # 10
    (INF, 0.02, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-1.73945, 2.55076e+00, -1.55852e+01, 5.63286e+01, -2.01179e+02, 4.31905e+02, -3.57624e+02),
    4: (-3.1935, 8.26777e+00, -8.19479e+01, 7.54371e+02, -5.09583e+03, 1.78101e+04, -2.44071e+04),
    7: (-23.1968, 6.57776e+00, -9.94286e+01, 7.52174e+02, -2.79487e+03, 4.3691e+03, -1.41223e+03),
    8: (-1.07182, 7.01018e+00, -1.29129e+02, 7.83284e+02, -2.07389e+03, 1.99522e+03, 5.96501e+01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12392998B2/example-3")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
