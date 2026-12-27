"""US9223120B2/example-3: telephoto lens, 12 elements, 1 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 1 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.02857, (1.48749, 70.23)),  # 1
    (-1.71461, 0.00057, None),
    (0.796385, 0.0571, (1.497, 81.54)),
    (-0.759012, 0.00571, None),
    (-0.731945, 0.01143, (1.788, 47.37)),  # 5
    (-4.617092, 0.00057, None),
    (0.341049, 0.06397, (1.497, 81.54)),
    (-3.863065, 0.08719, None),
    (-1.924876, 0.01149, (1.48749, 70.23)),
    (0.194502, 0.05408, (1.497, 81.54)),  # 10
    (-2.320804, 0.01196, None),
    (-0.949617, 0.00846, (1.51742, 52.43)),
    (0.213237, 0.07295, None),
    (INF, 0.07574, None),  # 14: stop
    (0.279702, 0.03409, (1.43875, 94.93)),  # 15
    (-1.277792, 0.02771, None),
    (-1.541299, 0.05715, (1.8, 29.84)),
    (-0.509157, 0.05665, None),
    (-0.567927, 0.01143, (1.6968, 55.53)),
    (0.184689, 0.12871, None),  # 20
    (0.274803, 0.06603, (1.6968, 55.53)),
    (-0.183191, 0.00857, (1.67003, 47.23)),
    (2147.483648, 0.05715, None),
    (INF, 0.01314, (1.51633, 64.14)),
    (INF, 0.08275, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9223120B2/example-3")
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
