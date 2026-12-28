"""US11307391B2/embodiment-5: telephoto lens, 9 elements, 143.416 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10  # not given in the patent
EPD = 143.416 / 2.88
HALF_FIELD = 8.481

ROWS = [  # radius, thickness, (index, Abbe number)
    (75.771, 6.069, (1.84666, 23.78)),  # 1
    (492.498, 20.673, None),
    (35.025, 7.641, (1.497, 81.61)),
    (-267.483, 1.745, (1.85478, 24.8)),
    (32.196, 5.806, None),  # 5
    (37.341, 5.426, (1.72916, 54.67)),
    (-1774.625, 1.988, None),
    (-1990.341, 1.0, (1.84666, 23.78)),
    (43.578, 10.096, None),
    (INF, 17.719, None),  # 10: stop
    (235.202, 3.418, (1.84666, 23.78)),
    (-55.114, 9.714, None),
    (-88.925, 1.0, (1.72916, 54.67)),
    (155.484, 8.186, None),
    (-27.002, 1.0, (1.72916, 54.67)),  # 15
    (-89.394, 0.3, None),
    (225.59, 3.864, (1.72825, 28.32)),
    (-67.719, 31.201, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11307391B2/embodiment-5")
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
