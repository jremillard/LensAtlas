"""US6115188A/example-15: telephoto lens, 15 elements, 589.1 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 589.1 / 4.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (248.202, 20.0, (1.496999, 81.6)),  # 1
    (-498.43, 41.18, None),
    (167.006, 13.8, (1.496999, 81.6)),
    (-9370.595, 3.95, None),
    (-423.56, 6.0, (1.834807, 42.7)),  # 5
    (267.381, 55.58, None),
    (143.102, 16.0, (1.43387, 95.1)),
    (-431.781, 19.02, None),
    (61.131, 8.0, (1.51633, 64.2)),
    (51.651, 24.07, None),  # 10
    (444.828, 5.0, (1.805181, 25.4)),
    (-175.088, 3.0, (1.834807, 42.7)),
    (109.777, 78.36, None),
    (INF, 3.0, None),  # 14: stop
    (110.947, 2.0, (1.805177, 25.4)),  # 15
    (43.577, 7.0, (1.638539, 55.4)),
    (-252.266, 1.5, None),
    (99.592, 4.5, (1.805181, 25.4)),
    (-196.139, 2.0, (1.58913, 61.2)),
    (42.436, 5.64, None),  # 20
    (-97.387, 2.0, (1.772499, 49.6)),
    (91.771, 3.5, None),
    (99.542, 8.0, (1.647689, 33.8)),
    (-56.012, 2.0, (1.805177, 25.4)),
    (-669.242, 5.0, None),  # 25
    (99.606, 5.0, (1.581439, 40.8)),
    (-224.105, 30.0, None),
    (INF, 20.0, None),
    (INF, 2.0, (1.51633, 64.2)),
    (INF, 68.3244, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6115188A/example-15")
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
