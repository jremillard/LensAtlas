"""US9170408B2/example-1: camera lens, 17 elements, 1 mm, f/1.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 1 / 1.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (2487.4354, 0.55, (1.84666, 23.78)),  # 1
    (13.3326, 2.59, (1.497, 81.54)),
    (-57.3944, 0.02, None),
    (21.772, 1.09, (1.834, 37.16)),
    (159.5909, 0.02, None),  # 5
    (10.9492, 1.29, (1.83481, 42.73)),
    (35.8126, 0.22, None),
    (9.5935, 0.2, (1.83481, 42.73)),
    (1.7889, 1.26, None),
    (-6.7526, 0.18, (1.83481, 42.73)),  # 10
    (7.313, 0.03, None),
    (3.5815, 1.03, (1.84666, 23.78)),
    (-4.9605, 0.18, (1.83481, 42.73)),
    (9.6273, 10.32, None),
    (INF, 1.24, None),  # 15: stop
    (11.6014, 0.64, (1.6516, 58.55)),
    (-9.8113, 0.07, None),
    (-8.0972, 0.2, (1.83481, 42.73)),
    (4.8976, 0.78, (1.74, 28.3)),
    (-31.4393, 0.74, None),  # 20
    (6.9839, 0.62, (1.497, 81.54)),
    (-103.052, 0.02, None),
    (7.0647, 0.22, (1.83481, 42.73)),
    (3.5862, 0.71, (1.497, 81.54)),
    (11.5212, 2.82, None),  # 25
    (5.0488, 0.67, (1.497, 81.54)),
    (-24.2779, 0.2, (1.90366, 31.32)),
    (4.9176, 0.11, None),
    (3.873, 1.0, (1.56867, 58.5)),
    (-5.0315, 0.49, None),  # 30
    (INF, 5.95, (1.51632, 64)),
    (INF, 0.0, (1.51632, 64)),
    (INF, 0.65, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    29: (-1.15195347, 4.1590738e-06, -7.9759801e-04, 1.8385139e-03, -3.73271e-03, 3.7234697e-03, -2.7756367e-03, 2.419033e-03, -1.931627e-03, 1.1289251e-03, -7.1096327e-04, 5.1791254e-04, -2.5816534e-04, 6.7230097e-05, -7.0580591e-06),
    30: (-3.6729173, -8.8896478e-08, -9.4290407e-04, -1.1365123e-03, 4.5699901e-04, 4.4474607e-05, 1.2328148e-05, -6.1872238e-05, 3.7844232e-05, -1.7144329e-05, -6.9488377e-06, 1.5163615e-05, -8.9789804e-06, 2.5042247e-06, -2.8028124e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9170408B2/example-1")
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
