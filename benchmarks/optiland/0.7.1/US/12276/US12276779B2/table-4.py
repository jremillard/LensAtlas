"""US12276779B2/table-4: wide-angle lens, 8 elements, 2.869 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.869 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.444544, 0.948576, (1.901, 37.05)),  # 1
    (2.478588, 1.979128, None),
    (-7.276827, 1.503437, (1.808, 40.92)),
    (-24.800514, 0.619772, None),
    (-6.76866, 0.799977, (2.001, 25.44)),  # 5
    (-3.96491, 0.097371, None),
    (INF, 0.498173, None),  # 7: stop
    (-6.659714, 1.138742, (1.456, 90.27)),
    (-2.84442, 0.591979, None),
    (18.410316, 1.394841, (1.593, 68.53)),  # 10
    (-5.273844, 0.706392, None),
    (-6.653891, 0.449775, (1.762, 26.61)),
    (3.522044, 2.114917, (1.593, 68.53)),
    (-19.868479, 0.199853, None),
    (8.927626, 1.457178, (1.497, 81.52)),  # 15
    (-20.0, 0.953293, None),
    (INF, 0.5, (1.517, 64.21)),
    (INF, 2.046675, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-5.056794, 6.877634e-03, -1.489699e-04, -5.843273e-05, 4.807285e-06, 0.0),
    4: (-49.785479, 1.790657e-02, 1.159873e-03, 4.991502e-05, 3.981873e-05, 0.0),
    15: (4.409979, -9.243431e-04, -5.623354e-05, -8.185366e-08, -6.693897e-07, 1.425841e-08),
    16: (-3.477865, 1.122641e-03, -7.09766e-05, 1.075966e-05, -1.610196e-06, 5.136719e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12276779B2/table-4")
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
