"""US2896506A/example-1: camera lens, 7 elements, 1 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.6024, 0.1, (1.7197, 50.2)),  # 1
    (1.398, 0.0028, None),
    (0.3943, 0.1361, (1.662, 57.7)),
    (4.792, 0.025, (1.6206, 38)),
    (0.2439, 0.1155, None),  # 5
    (INF, 0.1289, None),  # 6: stop
    (-0.2562, 0.0428, (1.785, 25.9)),
    (-0.3443, 0.0028, None),
    (-1.516, 0.1472, (1.7197, 50.2)),
    (-0.4267, 0.0028, None),  # 10
    (1.944, 0.0889, (1.691, 54.1)),
    (-2.903, 0.0333, (1.785, 25.9)),
    (5.855, 0.5637, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2896506A/example-1")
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
