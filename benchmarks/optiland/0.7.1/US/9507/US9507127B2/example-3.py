"""US9507127B2/example-3: camera lens, 7 elements, 4.82 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.82 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.4885, 0.9, (1.7725, 49.6)),  # 1
    (4.215, 2.2, None),
    (57.7016, 3.0624, (1.6889, 31.1)),
    (-10.9634, 0.3001, None),
    (36.949, 3.4767, (1.618, 63.3)),  # 5
    (-7.1861, 0.2, None),
    (INF, 0.7499, None),  # 7: stop
    (-10.0009, 1.0, (1.8052, 25.4)),
    (12.9243, 0.6, None),
    (-422.9977, 3.0001, (1.6935, 53.2)),  # 10
    (-5.9633, 0.1072, None),
    (7.0131, 3.5, (1.618, 63.3)),
    (-7.4273, 0.88, None),
    (-5.7143, 0.9001, (1.7847, 26.3)),
    (20.0, 0.7, None),  # 15
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 2.098, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    3: (0.0, 3.9174131e-03, -3.6453651e-03, 1.3998443e-03, -5.8434217e-04, 7.0852888e-05, 9.9541709e-05, -4.7335262e-05, 6.047655e-06, 0.0),
    10: (0.0, -9.1930626e-04, 2.6210642e-04, -5.1547775e-04, -7.176613e-04, 6.0961095e-04, -1.8934937e-04, 8.556618e-06, 3.5780252e-06, -1.8091868e-07),
    11: (0.0, 6.0059266e-03, -1.0130481e-02, 6.862911e-03, -1.217826e-03, -7.3636161e-04, 2.4605836e-04, 6.7182256e-05, -3.8997464e-05, 4.6757708e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507127B2/example-3")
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
