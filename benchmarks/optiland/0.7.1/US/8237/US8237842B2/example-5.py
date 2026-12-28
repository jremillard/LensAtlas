"""US8237842B2/example-5: wide-angle lens, 6 elements, 10 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 10 / 2
HALF_FIELD = 75.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (58.8735, 5.17346, (1.700394, 53.868)),  # 1
    (15.52039, 16.81376, None),
    (627.2788, 4.31122, (1.508385, 64.14)),
    (11.67276, 6.46683, None),
    (28.05962, 16.38264, (1.778828, 25.426)),  # 5
    (-28.05962, 0.43112, None),
    (INF, 2.15561, None),  # 7: stop
    (INF, 4.31122, (1.778828, 25.426)),
    (14.00909, 13.36478, (1.629519, 60.077)),
    (-37.86187, 0.86224, None),  # 10
    (34.08571, 8.62244, (1.788074, 46.571)),
    (INF, 18.10719, None),
]

ASPHERES = {  # surface: K, A4
    10: (0.0, 5.5e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8237842B2/example-5")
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
