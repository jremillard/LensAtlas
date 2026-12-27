"""US9696520B2/embodiment-3: camera lens, 9 elements, 0.805 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 0.805 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.31827, 3.590254, (1.834, 37.160487)),  # 1
    (8.199993, 2.999932, None),
    (14.18683, 1.142584, (1.743299, 49.221606)),
    (4.747653, 1.98049, None),
    (10.5936, 2.001565, (1.743299, 49.221606)),  # 5
    (1.518124, 1.400966, None),
    (14.61463, 0.4999947, (1.696797, 55.532241)),
    (2.725911, 4.996861, (1.84666, 23.77794)),
    (-4.690879, 0.1326738, None),
    (INF, 0.1373505, None),  # 10: stop
    (-50.00004, 1.17864, (1.696797, 55.532241)),
    (-1.807204, 0.5167029, (1.84666, 23.77794)),
    (15.27071, 0.09996228, None),
    (4.808219, 2.034078, (1.58913, 61.135024)),
    (-8.122065, 0.8981988, None),  # 15
    (4.04169, 2.092175, (1.58913, 61.135024)),
    (-3.981513, 0.2, None),
    (INF, 0.3, (1.5168, 64.167336)),
    (INF, 0.948, None),
    (INF, 0.5, (1.5168, 64.167336)),  # 20
    (INF, 0.151991, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (1.899669, -2.69805e-04, -1.21194e-04, 3.65e-06, 1.39e-07, -6.78e-09),
    6: (-0.9248761, 3.237759e-03, -1.67584e-04, 0.0, 4.03e-05, 0.0),
    16: (-0.9840762, -3.70541e-04, 9.57e-05, 3.43e-05, -6.13e-06, 0.0),
    17: (-8.476654, 5.23031e-03, 3.13991e-04, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9696520B2/embodiment-3")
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
