"""US9453988B2/example-19: camera lens, 6 elements, 4.52 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.52 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.8269, 0.9, (1.755, 52.3)),  # 1
    (3.5076, 3.29083, None),
    (10.3982, 3.2, (1.83481, 42.7)),
    (-7.4325, -0.1, None),
    (INF, 1.41204, None),  # 5: stop
    (-46.42232, 0.7, (1.6336, 23.6)),
    (4.2133, 0.5, None),
    (12.9394, 2.1, (1.53114, 55.4)),
    (-4.3026, 0.18001, None),
    (6.8639, 2.3, (1.53114, 55.4)),  # 10
    (-17.1785, 0.8, None),
    (-6.9401, 0.7, (1.6336, 23.6)),
    (INF, 0.05, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 2.78096, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, 4.2268845e-04, -2.9049413e-02, -3.29131e-03, 7.9843926e-03, -2.0196475e-03, 1.428133e-04, 0.0, 0.0),
    7: (-1.0, -5.7328594e-03, -1.7099312e-02, -1.6654641e-02, 1.8011679e-02, -5.681526e-03, 5.2836476e-04, 7.7273291e-05, -1.4400348e-05),
    8: (0.0, 0.0, 5.018126e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.0, 1.0122333e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, 6.1616635e-03, -8.1441051e-03, 1.2772099e-02, -6.6635126e-03, 1.5385749e-03, -1.3074054e-04, 0.0, 0.0),
    11: (0.0, 1.6664907e-03, -1.0318695e-02, 9.0519784e-04, 2.7390426e-03, -1.2610988e-03, 1.8479877e-04, 0.0, 0.0),
    12: (-1.0, -5.6850954e-03, 7.0027198e-05, -4.9227644e-03, 3.6117474e-03, -1.286091e-03, 1.7939766e-04, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9453988B2/example-19")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
