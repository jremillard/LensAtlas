"""US12529871B2/embodiment-2: wide-angle lens, 7 elements, 4.738 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.738 / 1.9
HALF_FIELD = 56.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.207, 1.0, (1.83, 42.7)),  # 1
    (5.349, 6.42, None),
    (-8.637, 4.66, (1.81, 40.9)),
    (-13.253, 0.08, None),
    (17.85, 2.4, (1.85, 32.3)),  # 5
    (-433.327, 0.143, None),
    (INF, 3.195, None),  # 7: stop
    (12.848, 3.129, (1.62, 63.4)),
    (-73.063, 0.153, None),
    (10.962, 3.237, (1.59, 68.5)),  # 10
    (-15.788, 0.849, (1.92, 18.9)),
    (12.407, 0.629, None),
    (13.842, 2.4, (1.81, 40.9)),
    (-47.622, 0.691, None),
    (INF, 1.0, (1.52, 64.2)),  # 15
    (INF, 5.011, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (-3.598, -3.095e-04, -8.092e-06, 4.427e-07, -2.853e-08, 6.936e-10),
    14: (48.999, 1.381e-04, -7.097e-06, 4.145e-07, -1.928e-08, 4.682e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12529871B2/embodiment-2")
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
