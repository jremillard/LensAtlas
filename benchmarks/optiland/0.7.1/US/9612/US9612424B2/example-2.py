"""US9612424B2/example-2: camera lens, 16 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 1 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.693126, 0.2534, (1.71299, 53.87)),  # 1
    (19.942578, 0.008, None),
    (2.360785, 0.0881, (1.618, 63.33)),
    (0.851096, 0.4962, None),
    (2.27808, 0.064, (1.59522, 67.74)),  # 5
    (1.059824, 0.3739, None),
    (-0.971602, 0.058, (1.80809, 22.76)),
    (7.419291, 0.1345, None),
    (-87.481333, 0.2841, (1.883, 40.76)),
    (-1.266124, 0.008, None),  # 10
    (2.255727, 0.2103, (1.84661, 23.78)),
    (-16.55395, 0.3833, None),
    (1.898081, 0.2886, (1.56908, 71.3)),
    (-1.033001, 0.048, (1.53172, 48.84)),
    (1.224501, 0.2491, None),  # 15
    (INF, 0.2635, None),  # 16: stop
    (17.615806, 0.1133, (1.84661, 23.78)),
    (-5.172735, 0.0517, None),
    (-6.73554, 0.056, (1.883, 40.76)),
    (0.995333, 0.265, (1.603, 65.44)),  # 20
    (-1.620938, 0.0812, None),
    (-0.843662, 0.048, (1.8, 29.84)),
    (-1.181843, 0.008, None),
    (-332.532646, 0.3624, (1.497, 81.54)),
    (-0.785537, 0.0721, (1.84661, 23.78)),  # 25
    (-1.214192, 0.008, None),
    (2147.483648, 0.2521, (1.883, 40.76)),
    (-1.620612, 0.008, None),
    (-2.226231, 0.06, (1.62004, 36.26)),
    (-4.752005, 0.2001, None),  # 30
    (INF, 0.0921, (1.51633, 64.14)),
    (INF, 1.1201, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9612424B2/example-2")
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
