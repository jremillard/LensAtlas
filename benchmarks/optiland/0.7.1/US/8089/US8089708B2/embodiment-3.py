"""US8089708B2/embodiment-3: camera lens, 10 elements, 18.4 mm, f/1.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 18.4 / 1.41
HALF_FIELD = 25.145

ROWS = [  # radius, thickness, (index, Abbe number)
    (-188.2024, 0.8, (1.72916, 54.68)),  # 1
    (18.1673, 4.2292, None),
    (22.445, 5.3522, (1.7725, 49.6)),
    (-56.7984, 0.2, None),
    (21.4436, 2.4934, (1.834, 37.16)),  # 5
    (43.7411, 0.4192, None),
    (17.9535, 5.2572, (1.60311, 60.64)),
    (-15.4934, 0.8, (1.61293, 37)),
    (9.2953, 2.7, None),
    (INF, 3.96, None),  # 10: stop
    (-7.6612, 0.8, (1.84666, 23.78)),
    (-72.7188, 3.0963, (1.883, 40.76)),
    (-12.3644, 0.2, None),
    (-51.3524, 2.5665, (1.816, 46.62)),
    (-20.0394, 0.2, None),  # 15
    (133.2347, 2.5741, (1.755, 52.32)),
    (-48.2728, 0.2, None),
    (37.5368, 2.7066, (1.72916, 54.68)),
    (-454.7809, 7.5, None),
    (INF, 1.0, (1.5168, 64.1)),  # 20
    (INF, 1.5, None),
    (INF, 1.87, (1.5168, 64.1)),
    (INF, 0.4, None),
    (INF, 0.7, (1.5168, 64.1)),
    (INF, 0.5, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8089708B2/embodiment-3")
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
