"""US11703666B2/embodiment-5: wide-angle lens, 6 elements, 5.327 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.327 / 1.6
HALF_FIELD = 59.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.436, 0.7, (1.8478, 40.12)),  # 1
    (3.351, 1.75, None),
    (-10.981, 4.8, (1.8081, 22.76)),
    (-8.073, 0.15, None),
    (INF, 1.84, None),  # 5: stop
    (10.29, 3.328, (1.5925, 66.92)),
    (-6.867, 0.15, None),
    (52.377, 2.55, (1.7292, 54.67)),
    (-7.854, 0.7, (1.7521, 25.05)),
    (7.307, 2.613, None),  # 10
    (8.864, 4.8, (1.618, 63.41)),
    (-54.282, 1.9, None),
    (INF, 0.9, (1.5163, 64.15)),
    (INF, 0.97, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.6382, -5.6239e-03, 4.7467e-04, -2.7748e-05, 7.1321e-07),
    2: (-2.435, 2.5196e-04, 6.1177e-04, -5.9906e-05, 2.9538e-06),
    6: (0.0, -3.7188e-04, 7.3101e-06, -5.3021e-07, 2.7372e-08),
    7: (0.0, 6.1847e-04, 1.0525e-05, -6.7956e-07, 3.4378e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11703666B2/embodiment-5")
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
