"""US9612426B2/example-5: camera lens, 10 elements, 1 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 1 / 2.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.732369, 0.0439, (1.62299, 58.16)),  # 1
    (1.251652, 0.002, None),
    (0.325418, 0.1015, (1.56384, 60.67)),
    (2.193252, 0.0074, None),
    (0.975494, 0.0187, (1.62004, 36.26)),  # 5
    (0.253837, 0.0243, None),
    (0.362121, 0.0494, (1.801, 34.97)),
    (1.342254, 0.0108, None),
    (-38.769344, 0.0159, (1.5927, 35.31)),
    (0.326313, 0.1143, None),  # 10
    (INF, 0.1089, None),  # 11: stop
    (-0.230383, 0.0254, (1.51823, 58.9)),
    (1.038439, 0.0821, (1.497, 81.61)),
    (-0.365134, 0.002, None),
    (-70.417915, 0.0796, (1.6516, 58.55)),  # 15
    (-0.498355, 0.0198, None),
    (20.274101, 0.0423, (1.83481, 42.73)),
    (-1.139294, 0.02, (1.80518, 25.42)),
    (-4.714885, 0.6045, None),
    (INF, 0.0076, (1.5231, 54.51)),  # 20
    (INF, 0.01, (1.5374, 61.72)),
    (INF, 0.000683, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9612426B2/example-5")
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
