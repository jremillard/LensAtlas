"""US9507127B2/example-8: camera lens, 7 elements, 5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.6205, 0.8, (1.7725, 49.6)),  # 1
    (3.48, 1.8847, None),
    (43.5111, 2.5, (1.9229, 20.9)),
    (-14.9446, 0.2999, None),
    (13.5452, 3.4985, (1.618, 63.3)),  # 5
    (-5.3399, 0.2, None),
    (INF, 0.6999, None),  # 7: stop
    (-34.4208, 0.8001, (1.9229, 18.9)),
    (6.5967, 0.8, None),
    (107.1736, 2.4033, (1.8061, 40.9)),  # 10
    (-9.1985, 0.1072, None),
    (6.1084, 3.0002, (1.618, 63.3)),
    (-21.7654, 0.8502, None),
    (-7.072, 0.8502, (1.6009, 41.4)),
    (INF, 0.7, None),  # 15
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 1.86174, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    3: (0.0, 1.5242656e-03, -1.0323877e-03, 3.2907309e-04, 8.8852663e-05, 2.7655784e-06, -4.5098642e-06, -1.072553e-06, 2.0841163e-07, 1.3587618e-07),
    4: (0.0, 4.7997895e-05, 8.8354584e-04, 7.3719851e-05, 4.1638268e-05, 1.1831154e-05, 9.0017482e-07, -5.9575796e-07, -9.5954288e-08, 2.0347678e-07),
    10: (0.0, -1.1988165e-03, 4.2757601e-04, 3.4279676e-04, -1.0844808e-04, -5.057648e-05, -7.0384156e-07, 6.1033321e-06, 6.9684092e-07, -6.4881703e-07),
    11: (0.0, 5.4218772e-06, -1.1359882e-04, -1.2913814e-04, 2.6333776e-05, 8.1017686e-06, -2.3128659e-06, -1.8265052e-06, -4.3161481e-07, 1.6922208e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507127B2/example-8")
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
