"""US11703666B2/embodiment-3: wide-angle lens, 6 elements, 5.329 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.329 / 1.6
HALF_FIELD = 63.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.2, 1.06, (1.8513, 40.1)),  # 1
    (3.413, 2.206, None),
    (-17.85, 6.2, (1.8081, 22.76)),
    (-10.35, 0.184, None),
    (INF, 2.512, None),  # 5: stop
    (13.875, 3.73, (1.592, 67.02)),
    (-8.204, 0.15, None),
    (17.26, 3.0, (1.7725, 49.61)),
    (-9.88, 0.7, (1.8081, 22.69)),
    (7.81, 2.565, None),  # 10
    (14.281, 3.49, (1.8513, 40.1)),
    (-499.513, 1.0, None),
    (INF, 0.9, (1.5163, 64.15)),
    (INF, 2.304, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.56465, -4.6442e-03, 2.2679e-04, -6.2466e-06, 7.437e-08),
    2: (-3.5828, 3.4297e-03, -2.692e-04, 3.0042e-05, -8.9093e-07),
    6: (0.19441, -2.9544e-04, -8.123e-06, 3.5242e-07, -1.5261e-08),
    7: (-0.04308, 2.2795e-04, -4.6133e-06, 2.5449e-07, -1.0877e-08),
    11: (-0.096812, -5.77e-04, 2.1224e-06, -6.8277e-07, 2.3953e-08),
    12: (-0.00033333, -1.2341e-03, 1.2296e-05, -3.2676e-07, 1.0563e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11703666B2/embodiment-3")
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
