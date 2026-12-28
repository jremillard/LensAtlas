"""US4124276A/embodiment-3: camera lens, 6 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (47.717, 8.64, (1.7495, 50.1)),  # 1
    (995.518, 9.37, None),
    (-71.607, 3.22, (1.6398, 34.7)),
    (35.967, 5.237, None),
    (INF, 2.153, None),  # 5: stop
    (650.716, 2.53, (1.54072, 46.8)),
    (35.711, 10.69, (1.72, 52.1)),
    (-54.216, 2.76, None),
    (-49.647, 5.78, (1.6968, 55.5)),
    (-34.73, 2.44, None),  # 10
    (-31.559, 3.22, (1.57616, 41.4)),
    (-48.743, 75.797, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4124276A/embodiment-3")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
