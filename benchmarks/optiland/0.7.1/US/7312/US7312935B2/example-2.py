"""US7312935B2/example-2: camera lens, 8 elements, 51.8 mm, f/1.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 51.8 / 1.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (57.969, 4.76, (1.7951, 48.3)),  # 1
    (-2707.826, 1.37, None),
    (31.136, 3.6, (1.885, 41)),
    (53.389, 1.76, None),
    (171.615, 4.3, (1.6636, 30.8)),  # 5
    (18.045, 1.0, (1.5912, 31.7)),
    (20.535, 7.32, None),
    (INF, 8.09, None),  # 8: stop
    (-18.791, 2.56, (1.861, 26.8)),
    (-355.861, 4.97, (1.7368, 52)),  # 10
    (-28.736, 0.15, None),
    (-146.911, 4.43, (1.8815, 41.2)),
    (-32.915, 0.15, None),
    (100.019, 3.19, (1.78, 50)),
    (-296.6298, 37.50668, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7312935B2/example-2")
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
