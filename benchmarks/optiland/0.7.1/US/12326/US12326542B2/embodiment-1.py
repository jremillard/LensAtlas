"""US12326542B2/embodiment-1: camera lens, 10 elements, 84 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 84 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (52.666, 8.676, (1.94595, 17.98)),  # 1
    (194.255, 5.0, None),
    (34.856, 10.554, (1.60311, 60.69)),
    (17746.93, 1.7, (1.94595, 17.98)),
    (25.829, 4.615, None),  # 5
    (32.439, 5.868, (1.8042, 46.5)),
    (141.515, 1.45428, None),
    (393.149, 1.7, (1.72825, 28.32)),
    (26.869, 9.25601, None),
    (INF, 1.455, None),  # 10: stop
    (85.562, 5.0, (1.84666, 23.78)),
    (19.536, 6.016, (1.83481, 42.72)),
    (146.613, 8.02, None),
    (115.367, 5.0, (1.5168, 64.2)),
    (54.896, 7.16, (1.92286, 20.88)),  # 15
    (-48.639, 5.07, None),
    (-44.573, 1.7, (1.7725, 49.62)),
    (651.176, 15.709, None),
    (INF, 2.5, (1.5168, 64.2)),
    (INF, 0.5, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12326542B2/embodiment-1")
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
