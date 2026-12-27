"""US9261678B2/example-1: camera lens, 16 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 1 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.542847, 0.3612, (1.7725, 49.6)),  # 1
    (14.098487, 0.0278, None),
    (3.071206, 0.1, (1.618, 63.33)),
    (1.301834, 0.8447, None),
    (3.061957, 0.0834, (1.80809, 22.76)),  # 5
    (1.221411, 0.2845, None),
    (12.970118, 0.0834, (1.497, 81.54)),
    (1.644818, 0.728, None),
    (16.630086, 0.5563, (1.8061, 40.92)),
    (-1.056614, 0.0828, (1.71736, 29.52)),  # 10
    (-9.734791, 0.0167, None),
    (19.045622, 0.2112, (1.84661, 23.78)),
    (-5.07432, 0.4357, None),
    (-2.492015, 0.084, (1.83481, 42.73)),
    (2.492015, 0.3051, (1.84139, 24.56)),  # 15
    (-2.981717, 0.1306, None),
    (INF, 0.2417, None),  # 17: stop
    (1.486442, 0.1389, (1.51633, 64.14)),
    (2.112515, 0.2734, None),
    (2.829996, 0.084, (1.80518, 25.42)),  # 20
    (1.359432, 0.3996, (1.497, 81.54)),
    (-5.901987, 0.0834, None),
    (2.146761, 0.0834, (1.80518, 25.42)),
    (1.44343, 0.0995, None),
    (2.797351, 0.5002, (1.497, 81.54)),  # 25
    (-1.165593, 0.0834, (1.80518, 25.42)),
    (-2.75972, 0.0378, None),
    (24.625244, 0.2112, (1.72342, 37.95)),
    (-3.935789, 0.1667, None),
    (INF, 0.1278, (1.5168, 64.2)),  # 30
    (INF, 1.5928, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9261678B2/example-1")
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
