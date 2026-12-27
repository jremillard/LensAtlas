"""US7126761B2/embodiment-1: camera lens, 8 elements, 74 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 74 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (53.61710222, 5.15352709, (1.751118, 32.0203)),  # 1: stop
    (-55.3882785, 7.45299917, None),
    (-29.4021317, 3.0, (1.744823, 28.0118)),
    (153.3705502, 6.1793, None),
    (38.00839083, 6.03659406, (1.491871, 69.9199)),  # 5
    (-165.678943, 2.20140471, None),
    (60.23046648, 3.0, (1.638997, 34.5361)),
    (29.8716607, 6.0118, None),
    (-60.6051538, 3.0, (1.755201, 27.5795)),
    (168.0378757, 9.16794612, None),  # 10
    (4400.600764, 7.80822089, (1.62041, 60.3236)),
    (-42.2103158, 0.1, None),
    (114.0586817, 6.38130649, (1.724122, 46.4918)),
    (-115.481562, 16.5857, None),
    (-109.0, 3.0, (1.755201, 27.5795)),  # 15
    (-259.447529, 15.4912, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7126761B2/embodiment-1")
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
