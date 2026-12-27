"""US10168513B2/example-4: camera lens, 20 elements, 19.174 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29
EPD = 19.174 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (75.43452, 2.3, (2.001, 29.13)),  # 1
    (36.6152, 11.626, None),
    (-158.53008, 2.199, (1.89919, 37.61)),
    (148.94755, 10.875, None),
    (70.61573, 3.941, (1.73914, 25.88)),  # 5
    (139.97863, 7.859, None),
    (-555.35725, 4.379, (1.58171, 70.12)),
    (-134.48299, 8.899, None),
    (104.16586, 2.199, (1.82385, 29)),
    (48.1813, 13.319, (1.51971, 77.73)),  # 10
    (-78.29202, 0.12, None),
    (69.10274, 3.29, (1.87983, 41.07)),
    (126.18802, 0.669, None),
    (50.22693, 4.744, (1.59263, 68.65)),
    (224.32942, 0.284, None),  # 15
    (69.37232, 1.201, (1.89999, 32.83)),
    (21.32743, 6.021, None),
    (-40.54826, 1.2, (1.59283, 68.62)),
    (52.95905, 0.119, None),
    (36.32561, 4.894, (1.87368, 22.97)),  # 20
    (-55.6343, 2.132, None),
    (-34.18995, 2.001, (1.9, 37.29)),
    (201.15049, 29.414, None),
    (99.24431, 1.051, (1.90001, 37.82)),
    (30.06991, 5.171, (1.44157, 94.18)),  # 25
    (-100.59908, 0.151, None),
    (44.55772, 2.242, (1.9, 36.27)),
    (216.58347, 16.893, None),
    (INF, 5.223, None),  # 29: stop
    (57.13395, 3.336, (1.83221, 44.11)),  # 30
    (353.92249, 9.74, None),
    (95.97311, 1.729, (1.70462, 34.5)),
    (23.86217, 7.81, (1.497, 81.54)),
    (-53.94742, 9.961, None),
    (51.91054, 8.793, (1.497, 81.54)),  # 35
    (-21.62364, 3.001, (1.96232, 31.74)),
    (258.48265, 0.0, None),
    (INF, 2.3, (1.51633, 64.14)),
    (INF, 25.968, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10168513B2/example-4")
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
