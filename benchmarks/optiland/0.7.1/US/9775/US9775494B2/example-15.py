"""US9775494B2/example-15: wide-angle lens, 4 elements, 1 mm, f/3.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1 / 3.57
HALF_FIELD = 59.74

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.6803, (1.883, 40.76)),  # 1
    (1.5386, 1.1825, None),
    (INF, 0.6803, (1.51633, 64.14)),
    (INF, 0.068, None),
    (INF, 3.9405, (1.883, 40.76)),  # 5
    (INF, 0.0, None),
    (INF, 0.3052, None),  # 7: stop
    (5.2193, 1.3688, (1.7725, 49.6)),
    (-4.3467, 0.102, None),
    (INF, 1.0204, (1.521, 65.13)),  # 10
    (INF, 0.1361, None),
    (2.5755, 1.6909, (1.58913, 61.14)),
    (-2.0613, 0.5201, (1.95906, 17.47)),
    (-13.8236, 0.6296, None),
    (INF, 0.5952, (1.51633, 64.14)),  # 15
    (INF, 0.017, (1.513, 64)),
    (INF, 0.6803, (1.61062, 50.49)),
    (INF, -0.039718, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9775494B2/example-15")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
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
