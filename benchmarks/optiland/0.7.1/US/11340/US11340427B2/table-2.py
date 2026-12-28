"""US11340427B2/table-2: camera lens, 7 elements, 15.488 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 15.488 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-14.494478, 2.371605, (1.613, 37.01)),  # 1
    (-63.149885, 0.261495, None),
    (INF, 1.802385, None),  # 3: stop
    (34.746436, 4.103308, (1.693, 53.2)),
    (-74.219015, 0.285721, None),  # 5
    (18.289763, 7.07252, (1.497, 81.59)),
    (-18.289763, 2.277053, None),
    (18.581112, 4.773657, (1.593, 67.33)),
    (-11.880198, 0.751239, (1.689, 31.16)),
    (11.880198, 0.452731, None),  # 10
    (12.035616, 3.044081, (1.911, 35.26)),
    (40.715315, 1.599017, None),
    (-13.192815, 0.802963, (1.693, 53.2)),
    (50.505483, 1.5, None),
    (INF, 0.4, (1.517, 64.2)),  # 15
    (INF, 2.027862, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-1.670138, -8.022639e-05, -4.302874e-07, -1.08551e-08, 7.123604e-11, 0.0),
    5: (-8.862262, -2.201658e-05, -1.618435e-07, -8.234636e-09, 9.767447e-11, 0.0),
    13: (-5.956645, -8.492779e-04, 5.495009e-05, -3.232166e-06, 1.033001e-07, -1.285605e-09),
    14: (-16.121277, -3.339555e-04, 3.810517e-05, -1.821911e-06, 3.618848e-08, -6.152127e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11340427B2/table-2")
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
