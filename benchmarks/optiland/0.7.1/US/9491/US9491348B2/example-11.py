"""US9491348B2/example-11: camera lens, 10 elements, 47 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 47 / 1.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (-42.182, 2.05, (1.910822, 35.3)),  # 1
    (-29.059, 1.0, (1.59551, 39.2)),
    (43.897, 0.5, None),
    (41.748, 2.23, (1.768015, 49.2)),
    (223.214, 2.73, None),  # 5
    (INF, 1.0, None),  # 6: stop
    (51.458, 1.0, (1.7552, 27.5)),
    (24.432, 9.2, (1.8042, 46.5)),
    (-49.853, 1.0, None),
    (54.661, 1.0, (1.487489, 70.4)),  # 10
    (20.856, 9.56, None),
    (45.758, 7.55, (1.618806, 63.9)),
    (-34.021, 0.0, None),
    (154.168, 4.51, (1.68893, 31.2)),
    (29.847, 12.61, None),  # 15
    (-24.433, 1.0, (1.56732, 42.8)),
    (-114.643, 2.04, (1.735001, 49.8)),
    (-60.366, 11.5, None),
    (INF, 2.0, (1.516798, 64.2)),
    (INF, 1.0, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 1.36704e-05, 9.88283e-09, -1.06398e-12, 2.74019e-14),
    10: (0.0, -1.16882e-05, -1.51685e-09, 0.0, 0.0),
    11: (0.0, -9.51295e-06, -1.97798e-08, 3.17626e-11, -1.92687e-13),
    13: (0.0, 4.5348e-06, -7.49023e-09, 5.17261e-11, -1.10212e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9491348B2/example-11")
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
