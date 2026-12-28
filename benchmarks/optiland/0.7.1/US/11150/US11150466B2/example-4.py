"""US11150466B2/example-4: telephoto lens, 18 elements, 588 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 588 / 4.12
HALF_FIELD = 2.11

ROWS = [  # radius, thickness, (index, Abbe number)
    (228.503, 15.36, (1.437, 95.1)),  # 1
    (-2577.136, 162.01, None),
    (131.311, 15.04, (1.437, 95.1)),
    (-260.464, 0.0, None),
    (-260.464, 1.6, (1.834, 37.34)),  # 5
    (226.189, 0.25, None),
    (92.135, 10.96, (1.437, 95.1)),
    (385.486, 45.08, None),
    (75.184, 4.17, (1.84666, 23.88)),
    (116.037, 0.15, None),  # 10
    (89.11, 2.0, (1.8042, 46.5)),
    (40.121, 11.55, (1.437, 95.1)),
    (188.425, 7.9, None),
    (INF, 3.59, None),  # 14: stop
    (357.665, 1.6, (1.59349, 67)),  # 15
    (60.453, 32.67, None),
    (234.16, 1.5, (1.89286, 20.36)),
    (51.127, 4.79, (1.738, 32.26)),
    (-323.381, 1.0, None),
    (77.098, 4.01, (1.80518, 25.46)),  # 20
    (-115.926, 1.3, (1.59349, 67)),
    (42.855, 4.05, None),
    (-103.664, 1.3, (1.816, 46.62)),
    (84.006, 3.91, None),
    (73.632, 2.85, (1.85478, 24.8)),  # 25
    (-4292.626, 44.64, None),
    (81.078, 6.3, (1.66565, 35.64)),
    (-115.382, 1.5, (1.89286, 20.36)),
    (330.497, 21.01, None),
    (-342.026, 2.2, (1.92119, 23.96)),  # 30
    (183.841, 5.54, None),
    (100.062, 4.98, (1.61293, 37)),
    (1575.517, 40.24, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11150466B2/example-4")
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
