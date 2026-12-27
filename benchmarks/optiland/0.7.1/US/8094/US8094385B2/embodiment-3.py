"""US8094385B2/embodiment-3: camera lens, 10 elements, 51.53 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11  # not given in the patent
EPD = 51.53 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (-92.182, 2.0, (1.69895, 30.05)),  # 1
    (53.861, 7.5, None),
    (70.104, 8.902, (1.83481, 42.72)),
    (-90.662, 10.855, None),
    (42.149, 5.189, (1.90366, 31.32)),  # 5
    (104.829, 0.2, None),
    (28.679, 4.0, (1.90366, 31.32)),
    (34.73, 1.717, None),
    (47.625, 1.9, (1.69895, 30.05)),
    (20.508, 7.736, None),  # 10
    (INF, 6.364, None),  # 11: stop
    (-27.699, 1.8, (1.75211, 25.05)),
    (84.671, 10.0, (1.618, 63.4)),
    (-21.121, 2.0, (1.84666, 23.78)),
    (-33.695, 0.2, None),  # 15
    (-192.166, 5.536, (1.90366, 31.32)),
    (-57.259, 0.2, None),
    (141.342, 3.783, (1.90366, 31.32)),
    (-247.927, 32.6, None),
    (INF, 2.0, (1.5168, 64.2)),  # 20
    (INF, 3.063179, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8094385B2/embodiment-3")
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


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
