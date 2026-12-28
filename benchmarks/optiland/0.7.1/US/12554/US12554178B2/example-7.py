"""US12554178B2/example-7: telephoto lens, 15 elements, 134.8 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 134.8 / 3.5
HALF_FIELD = 9.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (54.285, 4.47, (1.497, 81.5)),  # 1
    (175.488, 0.1, None),
    (62.007, 6.53, (1.497, 81.5)),
    (-102.174, 1.89, (1.52918, 50)),
    (721.22, 0.2, None),  # 5
    (1038.719, 1.87, (1.59134, 40.1)),
    (33.196, 6.67, (1.49643, 82.3)),
    (219.015, 2.56, None),
    (INF, 5.01, None),  # 9: stop
    (-60.57, 1.91, (1.51735, 52.4)),  # 10
    (-83.862, 1.93, None),
    (210.422, 2.69, (1.85843, 39.7)),
    (-352.528, 4.2, None),
    (56.588, 3.79, (1.85935, 41.5)),
    (-197.056, 0.99, None),  # 15
    (-50.29, 1.54, (1.497, 81.5)),
    (-75.257, 2.24, None),
    (-93.444, 2.0, (1.60675, 38.4)),
    (45.839, 3.08, None),
    (-561.937, 1.49, (1.7303, 54.6)),  # 20
    (22.413, 3.85, (1.77873, 26.3)),
    (-58.245, 1.33, None),
    (-60.248, 1.56, (1.88984, 28)),
    (32.866, 25.14, None),
    (56.197, 1.68, (1.84676, 23.8)),  # 25
    (41.985, 9.51, (1.5129, 79.2)),
    (-60.618, 37.11, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, 5.80635e-05, -1.95819e-07, 6.45765e-10, -1.20488e-12),
    17: (0.0, 6.03692e-05, -1.96058e-07, 7.21946e-10, -1.50213e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12554178B2/example-7")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
