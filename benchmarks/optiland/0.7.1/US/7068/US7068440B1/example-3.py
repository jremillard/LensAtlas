"""US7068440B1/example-3: camera lens, 13 elements, 7.91 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 7.91 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (60.024, 1.2, (1.84666, 23.78)),  # 1
    (30.011, 4.209, None),
    (INF, 18.591, (1.84666, 23.78)),
    (INF, 0.1, None),
    (53.655, 2.734, (1.497, 81.61)),  # 5
    (-60.633, 0.1, None),
    (29.688, 2.476, (1.48749, 70.44)),
    (-1164.972, 1.0, None),
    (-906.027, 0.8, (1.8061, 40.72)),
    (10.805, 3.591, None),  # 10
    (-13.012, 0.8, (1.72916, 54.67)),
    (17.295, 2.42, (1.84666, 23.78)),
    (-27.745, 20.809, None),
    (INF, 0.1, None),  # 14: stop
    (18.128, 1.599, (1.58913, 61.25)),  # 15
    (-562.993, 0.1, None),
    (INF, 9.78, None),
    (INF, 0.1, None),
    (-2983.205, 2.113, (1.497, 81.61)),
    (-10.941, 0.8, (1.834, 37.34)),  # 20
    (-47.672, 18.057, None),
    (22.371, 4.684, (1.48749, 70.44)),
    (-34.162, 0.1, None),
    (16.846, 5.242, (1.5168, 64.2)),
    (-23.369, 13.588, (1.8061, 40.72)),  # 25
    (15.694, 1.0, None),
    (9.383, 2.649, (1.53048, 55.72)),
    (12.912, 1.808, None),
    (INF, 1.5, (1.5168, 64.2)),
    (INF, 0.5, None),  # 30
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 1.002, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -3.2858252e-05, -3.4682241e-07, 1.5757473e-08, -1.9113182e-10, 0.0),
    15: (0.0, -6.6708457e-06, 1.4542536e-07, -2.1146496e-09, 2.387431e-11, 2.5713689e-20),
    26: (0.0, 1.271368e-04, 1.3110898e-06, -2.0735913e-08, 1.6118391e-10, -1.2895118e-19),
    27: (0.0, -1.4341127e-04, 3.0325945e-06, -1.4878515e-07, -6.3944916e-09, 1.352506e-10),
    28: (0.0, -2.1916599e-04, 8.4954457e-06, -6.9404007e-07, -3.3190203e-09, 2.9244007e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7068440B1/example-3")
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
