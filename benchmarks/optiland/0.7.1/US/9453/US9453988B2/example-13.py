"""US9453988B2/example-13: camera lens, 6 elements, 4.69 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.69 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-22.0052, 0.9, (1.58913, 61.1)),  # 1
    (3.5922, 2.27409, None),
    (8.0363, 3.85, (1.83481, 42.7)),
    (-7.3552, -0.1, None),
    (INF, 1.31179, None),  # 5: stop
    (-732.6867, 0.7, (1.6336, 23.6)),
    (3.419, 0.6, None),
    (11.0368, 1.94421, (1.53114, 55.4)),
    (-4.6112, 0.18, None),
    (6.3978, 2.35, (1.53114, 55.4)),  # 10
    (-16.0027, 0.7, None),
    (-8.9468, 0.7, (1.6336, 23.6)),
    (INF, 0.05, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 2.95348, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, 1.5400572e-02, -5.6085666e-02, 1.6207147e-02, 3.074071e-03, -2.2465912e-03, 3.1729655e-04, 0.0, 0.0),
    7: (-1.0, 4.2760434e-03, -3.5861708e-02, -4.1717543e-03, 1.5729546e-02, -6.1925687e-03, 6.8377284e-04, 7.7273291e-05, -1.4400348e-05),
    8: (0.0, 0.0, 3.0081458e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.0, 6.1762046e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, 1.3367745e-03, 7.8618033e-04, 4.0502635e-03, -2.665029e-03, 7.2962556e-04, -7.0745818e-05, 0.0, 0.0),
    11: (0.0, 6.0625583e-03, -1.3742771e-02, 1.0660019e-02, -3.9508039e-03, 8.6294777e-04, -6.8442808e-05, 0.0, 0.0),
    12: (-1.0, -1.5730696e-02, 2.7415285e-02, -2.787587e-02, 1.4653916e-02, 3.8805195e-03, 4.096454e-04, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9453988B2/example-13")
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
