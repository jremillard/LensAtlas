"""US9335527B2/embodiment-5: camera lens, 9 elements, 4.84 mm, f/3.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.84 / 3.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.7061, 0.5, (1.92286, 20.88)),  # 1: stop
    (13.851, 2.47, (1.61738, 63.71)),
    (-100.6428, 0.535, None),
    (-43.7744, 0.3948, (1.8061, 40.73)),
    (5.9833, 1.9676, None),  # 5
    (-310.7674, 0.5962, (1.5147, 63.78)),
    (8.1389, 0.1601, None),
    (8.3673, 1.258, (2.1042, 17.02)),
    (14.587, 11.521, None),
    (4.4267, 1.4628, (1.589, 61.05)),  # 10
    (-13.0662, 0.1, None),
    (5.1827, 0.9174, (1.6258, 35.74)),
    (30.3011, 0.35, (1.805, 25.45)),
    (3.1673, 4.498, None),
    (32.3776, 1.6189, (1.5312, 56.51)),  # 15
    (-13.5041, 3.781, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.3, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.273, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.418705e-05, 2.127073e-08, -4.671336e-10, 0.0),
    6: (-10.0, -2.397155e-03, 1.280435e-04, -2.730769e-06, 5.390368e-08),
    7: (0.186565, -2.681391e-03, 1.575167e-04, -3.859581e-06, 7.495292e-08),
    10: (-0.605858, -3.401302e-04, -9.57419e-06, 1.353175e-05, -1.273953e-06),
    11: (-9.946736, 2.413661e-04, 1.190952e-05, 1.200669e-05, -1.276523e-06),
    15: (-0.879655, 1.316549e-03, -1.37929e-04, 8.068762e-06, -1.692232e-07),
    16: (-2.854375, 1.961353e-03, -2.101189e-04, 1.128515e-05, -2.25441e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9335527B2/embodiment-5")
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
