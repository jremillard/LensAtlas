"""US7471462B2/embodiment-2: zoom lens, 12 elements, 56.9 mm, f/4.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 56.9 / 4.16

ROWS = [  # radius, thickness, (index, Abbe number)
    (80.99515, 4.75045, (1.51633, 64.14)),  # 1
    (-808.56, 0.15, None),
    (77.54341, 2.6, (1.801, 34.97)),
    (41.96489, 5.6768, (1.497, 81.54)),
    (338.8565, 7.19326, None),  # 5
    (-209.128, 1.4, (1.713, 53.87)),
    (19.23569, 3.20257, (1.84666, 23.93)),
    (44.55107, 2.32179, None),
    (-43.5451, 1.1, (1.804, 46.57)),
    (278.5068, 31.47406, None),  # 10
    (52.26289, 2.99623, (1.63854, 55.38)),
    (-95.0852, 0.15, None),
    (47.03856, 2.89978, (1.60311, 60.64)),
    (-231.037, 1.56909, None),
    (INF, 0.49801, None),  # 15: stop
    (30.2435, 2.78922, (1.48749, 70.23)),
    (226.3014, 0.60067, None),
    (-125.291, 3.02154, (1.84666, 23.78)),
    (49.05197, 11.42731, None),
    (65.37414, 2.01377, (1.834, 37.16)),  # 20
    (23.64292, 8.70092, None),
    (47.7313, 2.36466, (1.68893, 31.07)),
    (-173.907, 52.4531, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7471462B2/embodiment-2")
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
