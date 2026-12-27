"""US9477081B2/example-4: wide-angle lens, 14 elements, 2.4 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 2.4 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (1000.0, 1.362, (1.58913, 61.25)),  # 1
    (13.53995, 3.615, None),
    (23.41074, 0.802, (1.497, 81.54)),
    (5.3714, 3.189, None),
    (-17.51861, 0.802, (1.497, 81.54)),  # 5
    (6.35685, 0.996, None),
    (50.23452, 0.939, (1.92286, 18.9)),
    (14.30412, 3.307, (1.738, 32.26)),
    (-8.91804, 0.252, None),
    (-6.39941, 2.65, (1.7725, 49.6)),  # 10
    (-11.37607, 1.084, None),
    (31.70089, 3.416, (1.804, 46.58)),
    (4.95924, 3.314, (1.59551, 39.24)),
    (-25.9754, 1.002, None),
    (INF, 0.851, None),  # 15: stop
    (7.5022, 0.76, (1.71299, 53.87)),
    (5.16773, 3.26, (1.497, 81.54)),
    (-11.04697, 0.171, None),
    (21.3561, 0.802, (1.883, 40.76)),
    (5.53129, 2.97, (1.43875, 94.93)),  # 20
    (-15.82839, 0.171, None),
    (7.75467, 3.556, (1.43875, 94.93)),
    (-7.12964, 0.81, (1.883, 40.76)),
    (-14.68923, 1.0, None),
    (INF, 0.8, (1.51633, 64.14)),  # 25
    (INF, 3.998, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A14
    1: (-45.188791, 3.3444915e-03, -9.650052e-04, 1.1911617e-04, -6.0616494e-06, -5.030706e-08, 1.0926306e-08, 3.3164664e-10, 5.3416634e-11, -1.1291363e-11, 3.3818303e-13, 5.747317e-15),
    2: (-0.39217937, 3.6885237e-03, -9.9882094e-04, 9.720697e-05, -3.6347312e-06, 3.8176255e-08, -7.3667705e-10, 5.1752922e-10, 2.0885563e-11, -1.3452948e-11, 4.7610892e-13, 1.2443537e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9477081B2/example-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
