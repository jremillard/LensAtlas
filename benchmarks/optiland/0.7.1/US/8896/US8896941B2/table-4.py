"""US8896941B2/table-4: camera lens, 6 elements, 35.9 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 35.9 / 1.85
HALF_FIELD = 22.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (115.219, 1.4, (1.58913, 61.18)),  # 1
    (26.7689, 9.51, None),
    (29.8387, 4.91, (1.804, 46.58)),
    (703.4539, 0.1, None),
    (21.2098, 4.32, (1.84666, 23.78)),  # 5
    (15.9246, 5.69, None),
    (INF, 13.349, None),  # 7: stop
    (-13.6299, 1.46, (1.84666, 23.78)),
    (-73.5907, 0.15, None),
    (-87.6775, 5.91, (1.74443, 49.55)),  # 10
    (-18.4345, 0.1, None),
    (601.1271, 4.87, (1.804, 46.58)),
    (-29.809, 37.3663, None),
    (INF, 1.5, (1.51633, 64.15)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -1.7876e-05, 3.0218e-08, -2.3459e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8896941B2/table-4")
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
