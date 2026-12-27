"""US10274698B2/example-3: camera lens, 22 elements, 51.488 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26
EPD = 51.488 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (127.00423, 2.0, (1.48749, 70.24)),  # 1
    (42.66604, 1.598, None),
    (43.69414, 5.0, (1.85896, 22.73)),
    (60.69499, 8.663, None),
    (-140.21011, 2.0, (1.801, 34.97)),  # 5
    (256.9909, 1.081, None),
    (187.17279, 6.87, (1.497, 81.54)),
    (-91.67863, 9.929, None),
    (56.56356, 2.0, (1.84667, 23.79)),
    (40.25739, 10.649, (1.43875, 94.66)),  # 10
    (14734.22239, 0.12, None),
    (62.01141, 5.105, (1.603, 65.44)),
    (191.54358, 1.094, None),
    (40.26894, 3.886, (1.48749, 70.24)),
    (20.70202, 7.214, None),  # 15
    (-173.50486, 1.21, (1.497, 81.54)),
    (22.41667, 4.377, (1.85025, 30.05)),
    (51.00575, 3.859, None),
    (-41.1725, 1.2, (1.755, 52.32)),
    (-785.22816, 28.57, None),  # 20
    (256.65707, 2.525, (1.834, 37.16)),
    (-109.07337, 0.2, None),
    (-168.05819, 4.581, (1.48749, 70.24)),
    (-28.32645, 1.41, (1.5927, 35.31)),
    (-72.20608, 10.937, None),  # 25
    (INF, 1.017, None),  # 26: stop
    (59.43515, 3.508, (1.56883, 56.04)),
    (-317.75521, 0.12, None),
    (35.0589, 7.299, (1.43875, 94.66)),
    (-37.96163, 1.2, (1.85025, 30.05)),  # 30
    (55.43706, 7.623, None),
    (119.41579, 4.297, (1.84667, 23.79)),
    (-45.52911, 1.752, None),
    (32.8612, 4.683, (1.6223, 53.17)),
    (-116.67145, 1.2, (1.95375, 32.32)),  # 35
    (26.07586, 18.796, None),
    (-25.76438, 1.2, (1.48749, 70.24)),
    (-46.44353, 0.563, None),
    (55.84867, 2.706, (1.95375, 32.32)),
    (205.1259, 5.0, None),  # 40
    (INF, 2.0, (1.51633, 64.14)),
    (INF, 24.408, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10274698B2/example-3")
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
