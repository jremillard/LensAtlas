"""US8854747B2/example-3: camera lens, 7 elements, 20 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 20 / 2.3
HALF_FIELD = 34.33

ROWS = [  # radius, thickness, (index, Abbe number)
    (-33.227, 0.7, (1.51742, 52.4)),  # 1
    (12.076, 1.46, None),
    (14.691, 3.95, (1.83481, 42.7)),
    (-62.386, 2.95, None),
    (INF, 1.79, None),  # 5: stop
    (20.852, 4.88, (1.883, 40.8)),
    (-8.162, 0.8, (1.7847, 26.3)),
    (21.452, 3.02, None),
    (-7.6, 0.8, (1.60342, 38)),
    (-129.698, 0.25, None),  # 10
    (54.254, 5.34, (1.883, 40.8)),
    (-16.889, 0.57, None),
    (-125.979, 2.46, (1.58313, 59.4)),
    (-22.664, 12.49, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -8.95334e-05, -3.30014e-07, -6.38181e-09, -7.20222e-14, -1.49295e-13),
    14: (0.0, 4.67959e-05, -3.01129e-07, -1.33569e-09, -9.23216e-12, 3.68884e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8854747B2/example-3")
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
