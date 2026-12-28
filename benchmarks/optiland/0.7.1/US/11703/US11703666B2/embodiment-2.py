"""US11703666B2/embodiment-2: wide-angle lens, 6 elements, 5.335 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.335 / 1.6
HALF_FIELD = 59.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.78, 1.0, (1.8411, 40.04)),  # 1
    (2.943, 2.333, None),
    (-21.774, 4.93, (1.8081, 22.76)),
    (-11.651, 0.608, None),
    (INF, 2.848, None),  # 5: stop
    (22.292, 3.16, (1.592, 67.02)),
    (-7.88, 0.15, None),
    (33.098, 3.25, (1.603, 65.46)),
    (-8.0, 0.7, (1.7618, 26.61)),
    (26.023, 0.15, None),  # 10
    (19.336, 2.65, (1.618, 63.41)),
    (-26.047, 1.0, None),
    (INF, 0.9, (1.5163, 64.15)),
    (INF, 6.321, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.5057, -5.6702e-03, 3.103e-04, -1.0347e-05, 1.5386e-07),
    2: (-2.7781, 2.6087e-03, -1.6268e-04, 2.1555e-05, -7.3796e-07),
    6: (0.0, -9.8803e-05, -3.2297e-06, 1.9857e-07, 8.7236e-09),
    7: (0.0, 2.6671e-04, -6.0984e-06, 4.9488e-07, -1.3612e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11703666B2/embodiment-2")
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
