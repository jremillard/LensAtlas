"""US11703666B2/embodiment-4: wide-angle lens, 6 elements, 5.331 mm, f/1.634. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.331 / 1.634
HALF_FIELD = 59.13

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.544, 1.746, (1.8478, 40.12)),  # 1
    (4.572, 4.619, None),
    (-38.415, 4.8, (1.8081, 22.76)),
    (-15.244, 0.15, None),
    (INF, 5.093, None),  # 5: stop
    (26.218, 3.338, (1.5925, 66.92)),
    (-11.179, 0.981, None),
    (16.438, 4.8, (1.7292, 54.67)),
    (-10.241, 0.7, (1.7521, 25.05)),
    (9.551, 1.718, None),  # 10
    (9.856, 4.8, (1.618, 63.41)),
    (-166.826, 1.9, None),
    (INF, 0.9, (1.5163, 64.15)),
    (INF, 2.47, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0043221, -1.2567e-03, 4.627e-05, -1.1569e-06, 1.3316e-08),
    2: (-1.0609, -8.0063e-04, 8.8794e-05, -2.804e-06, 6.1943e-08),
    6: (0.0, -2.5227e-05, -6.8084e-07, -9.4821e-09, 6.4165e-10),
    7: (0.0, 1.1878e-04, 5.752e-07, -3.7237e-08, 8.4484e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11703666B2/embodiment-4")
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
