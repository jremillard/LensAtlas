"""US12078781B2/example-4: camera lens, 9 elements, 30.58 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 30.58 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-74.9093, 1.51, (1.80139, 45.45)),  # 1
    (15.0, 4.44, None),
    (24.3469, 2.77, (1.89286, 20.36)),
    (-37.9748, 3.17, None),
    (INF, 4.2, None),  # 5: stop
    (-13.0, 1.85, (1.95375, 32.32)),
    (-17.0777, 0.5, None),
    (94.5698, 1.0, (2.1042, 17.02)),
    (17.6079, 7.41, (1.497, 81.54)),
    (-22.6664, 0.1, None),  # 10
    (40.9761, 4.46, (1.72903, 54.04)),
    (-18.9513, 1.5, None),
    (42.7802, 0.7, (2.001, 29.13)),
    (15.6323, 13.0, None),
    (53.9943, 4.3, (1.98613, 16.48)),  # 15
    (-37.4688, 1.11, (1.6398, 34.47)),
    (24.4565, 20.12, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 0.007523, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.9513673e-04, -1.4336499e-05, 3.0349421e-07, -3.208904e-09, -2.4883589e-11, 1.0388309e-12, -7.9051067e-15),
    2: (0.0, 5.1070948e-04, -1.1154994e-05, 1.0643003e-07, 1.7580614e-09, -5.715946e-11, 9.2715306e-14, 5.7177817e-15),
    11: (0.0, -5.0278071e-05, 2.0210526e-07, -1.0746625e-08, -7.1777986e-11, 1.4612941e-12, 4.3964308e-15, -4.2641527e-16),
    12: (0.0, -4.7735075e-06, 8.9720488e-08, -9.457855e-09, -9.7421867e-12, 4.3408532e-13, 3.3658735e-16, -1.6719442e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12078781B2/example-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
