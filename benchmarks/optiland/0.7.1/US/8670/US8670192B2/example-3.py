"""US8670192B2/example-3: camera lens, 5 elements, 5.66 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.66 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-24.8732, 1.4375, (1.58913, 61.1)),  # 1
    (4.1704, 2.5882, None),
    (9.6571, 4.1894, (1.7725, 49.6)),
    (-8.0848, 0.8425, None),
    (INF, 2.4039, None),  # 5: stop
    (-3.6498, 0.8414, (1.61396, 25.5)),
    (8.0394, 0.1803, None),
    (5.0595, 2.0273, (1.53389, 56)),
    (-6.8684, 0.2404, None),
    (8.043, 1.9232, (1.53389, 56)),  # 10
    (-17.3958, 4.8079, None),
    (INF, 0.601, (1.5168, 64.2)),
    (INF, 1.939, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, 1.8103973e-03, -4.593792e-04, -1.5305922e-04, 4.204002e-06, 1.4878858e-05, 5.5843645e-06, -9.0963383e-06, -1.2982838e-06),
    7: (-1.0, -9.8500762e-04, -9.282615e-04, -1.4349474e-04, 2.7421138e-05, -1.5126228e-07, -5.4907272e-05, 1.7736183e-05, -2.749841e-06),
    8: (-4.1504, -5.1313165e-05, 2.0519489e-03, 2.5211976e-05, -1.9168902e-05, -7.1722144e-06, -6.2697628e-07, -3.3842052e-06, 1.4070489e-06),
    9: (-6.247, -2.7391151e-03, -2.6653303e-04, -8.2752921e-06, 1.1257296e-04, 2.230524e-05, 1.2367841e-05, 0.0, 0.0),
    10: (-1.0, -2.9066131e-03, -2.7316084e-04, -2.7034027e-05, -5.7440108e-06, 1.2514596e-05, 1.4305247e-05, 0.0, 0.0),
    11: (-1.0, 2.3667547e-03, 1.0136395e-04, -7.9998417e-05, -4.3871636e-05, 8.0042145e-06, 2.3254611e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8670192B2/example-3")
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
