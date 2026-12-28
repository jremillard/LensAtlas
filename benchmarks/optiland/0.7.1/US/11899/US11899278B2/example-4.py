"""US11899278B2/example-4: telephoto lens, 13 elements, 130.957 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 130.957 / 1.85
HALF_FIELD = 9.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (91.4472, 5.8805, (1.61997, 63.88)),  # 1
    (182.0945, 0.4, None),
    (47.0377, 11.5, (1.437, 95.1)),
    (97.0443, 2.0873, None),
    (55.6824, 2.8955, (2.001, 29.13)),  # 5
    (37.2222, 0.9793, None),
    (39.2118, 11.5, (1.55032, 75.5)),
    (143.303, 1.7386, None),
    (72.9931, 5.6237, (1.58313, 59.38)),
    (196.3695, 3.0, None),  # 10
    (122.903, 3.0582, (1.95906, 17.47)),
    (442.0137, 1.9, (1.8042, 46.5)),
    (37.1784, 4.6215, None),
    (131.0165, 1.6, (1.72916, 54.67)),
    (60.4066, 18.1666, None),  # 15
    (INF, 12.4024, None),  # 16: stop
    (80.3111, 1.25, (1.74077, 27.76)),
    (42.3231, 5.5, (1.61997, 63.88)),
    (-87.2511, 11.8342, None),
    (253.3744, 9.7391, (1.8061, 33.27)),  # 20
    (-64.8939, 1.29, (1.51742, 52.15)),
    (76.3988, 5.0, None),
    (-65.7371, 1.28, (1.7433, 49.22)),
    (-473.4994, 18.0724, None),
    (INF, 2.5, (1.5168, 64.2)),  # 25
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.244522e-06, -3.451236e-10, -5.801672e-14, 9.08222e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11899278B2/example-4")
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
