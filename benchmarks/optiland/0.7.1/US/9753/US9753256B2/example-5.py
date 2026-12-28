"""US9753256B2/example-5: camera lens, 6 elements, 9.72 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 9.72 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.6032, 1.3, (1.5891, 61.1)),  # 1
    (5.6032, 1.71617, None),
    (12.8058, 2.5, (1.5176, 63.5)),
    (-15.0189, 0.1, None),
    (6.4326, 2.65, (1.883, 40.8)),  # 5
    (16.495, 0.97343, None),
    (INF, 0.30013, None),  # 7: stop
    (-60.3046, 0.70002, (1.9229, 18.9)),
    (5.3341, 1.01135, None),
    (-13.5096, 2.41838, (1.883, 40.8)),  # 10
    (-7.2075, 0.10012, None),
    (7.9925, 2.30001, (1.618, 63.3)),
    (-100.0, 4.7, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.33203, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    3: (-1.0, -1.5956838e-03, 1.6278411e-03, -8.9229534e-04, 2.763466e-04, -4.0595779e-05, -1.5036099e-05, 7.9513119e-06, -1.1015155e-06),
    4: (-1.0, -7.5282923e-04, 7.6954353e-04, -7.4759447e-04, 1.8316344e-04, -1.2693897e-05, -6.2600067e-06, 1.7732812e-06, -2.4531953e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753256B2/example-5")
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
