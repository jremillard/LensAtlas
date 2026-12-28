"""US12535661B2/example-2: camera lens, 7 elements, 12.399 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 12.399 / 1.3
HALF_FIELD = 32.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (-12.6, 1.0, (1.65412, 39.7)),  # 1
    (41.811, 0.39, None),
    (13.558, 3.34, (1.85135, 40.1)),
    (-17.486, 2.58, None),
    (INF, -0.16, None),  # 5: stop
    (16.386, 2.64, (1.7725, 49.6)),
    (-16.237, 0.46, (1.95906, 17.5)),
    (18.692, 1.2, None),
    (364.889, 0.49, (1.51742, 52.4)),
    (11.336, 3.91, (1.95375, 32.3)),  # 10
    (-33.666, 4.46, None),
    (-13.17, 1.2, (1.5311, 55.9)),
    (23.204, 0.79, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.11, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -1.35241e-04, -8.30587e-07, 1.456e-08, 0.0, 0.0),
    4: (0.0, 7.0483e-05, -1.17794e-06, 1.9058e-08, 0.0, 0.0),
    12: (0.0, -3.51146e-03, 1.08913e-04, -2.33209e-06, 2.61924e-08, -7.96411e-11),
    13: (0.0, -2.55539e-03, 6.82893e-05, -1.03255e-06, 8.08461e-09, -2.43705e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12535661B2/example-2")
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
