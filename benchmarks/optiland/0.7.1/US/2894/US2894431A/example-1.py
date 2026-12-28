"""US2894431A/example-1: camera lens, 7 elements, 100 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (97, 12.6, (1.613, 59.5)),  # 1
    (456.3, 1.3, None),
    (54.5, 24.0, (1.613, 59.5)),
    (INF, 4.0, (1.5704, 48.1)),
    (33.3, 12.1, None),  # 5
    (INF, 13.0, None),  # 6: stop
    (-46.2, 5.4, (1.6545, 33.8)),
    (63.9, 26.2, (1.62, 60)),
    (-63.9, 0.6, None),
    (97, 9.1, (1.62, 60)),  # 10
    (INF, 0.6, None),
    (136.85, 26.9, (1.62, 60)),
    (-276.9, 45.776, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2894431A/example-1")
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
