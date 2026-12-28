"""US6621643B2/example-1: zoom lens, 14 elements, 50 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 50 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    6: (5.2788, -1.1851e-06, 1.417e-06, 0.0, -9.0614e-09, 0.0, -8.3202e-11, 0.0, 1.3488e-12, 0.0, -3.8798e-15),
    22: (-100.9999, -2.3379e-06, -1.615e-05, 0.0, -2.1098e-07, 0.0, 7.4305e-10, 0.0, 1.7382e-11, 0.0, 0.0),
    23: (1.1022, -3.5074e-06, -1.2621e-05, 0.0, -5.8347e-08, 0.0, -4.5042e-10, 0.0, 2.2333e-11, 0.0, -3.2891e-15),
    25: (575.7229, -6.9399e-06, -3.8277e-05, 6.5412e-08, -5.6657e-09, 0.0, -7.0116e-10, 0.0, 3.7914e-12, 0.0, 1.6919e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, (index, Abbe number)
    (85.2964, 1.8, (1.84666, 23.78)),  # 1
    (52.3479, 6.8, (1.64, 60.09)),
    (-11096.962, 0.1, None),
    (57.2728, 3.85, (1.49782, 82.52)),
    (232.6502, 9.21209, None),  # 5
    (113.7061, 0.05, (1.55389, 38.09)),
    (98.4767, 1.6, (1.83481, 42.72)),
    (15.1317, 4.8, None),
    (-49.006, 0.9, (1.7725, 49.61)),
    (59.9897, 0.1, None),  # 10
    (25.8325, 3.5, (1.80809, 22.76)),
    (-56.8121, 0.95, None),
    (-25.2334, 0.9, (1.7725, 49.61)),
    (500, 12.10583, None),
    (INF, 0.5, None),  # 15: stop
    (24.4453, 4.3, (1.49782, 82.52)),
    (-38.9608, 0.1, None),
    (23.8212, 2.05, (1.49782, 82.52)),
    (46.3499, 2.7, None),
    (-24.7866, 1.0, (1.84666, 23.78)),  # 20
    (-55.682, 3.31464, None),
    (103.4624, 3.5, (1.5168, 64.1)),
    (-29.2538, 0.0, None),
    (INF, 7.85, None),
    (-311.1355, 0.2, (1.55389, 38.09)),  # 25
    (-100, 1.3, (1.804, 46.58)),
    (125.3392, 56.5296, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6621643B2/example-1")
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
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
