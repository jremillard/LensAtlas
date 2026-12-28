"""US7382548B2/example-2: camera lens, 11 elements, 7.9 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 7.9 / 3.6

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    2: (0.0, 2.9786e-05, 9.5591e-08, -6.326e-10, 1.1066e-11),
    17: (0.0, 0.00046121, 7.451e-06, 2.3644e-07, 6.7327e-09),
    22: (0.0, -0.00014868, 2.7434e-05, -3.0181e-07, 0.0),
    23: (0.0, 0.0010728, 2.1935e-06, 5.349e-07, 0.0),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (-21.349, 0.73, (1.97665, 21.99)),  # 1
    (-60.669, 0.15, None),
    (34.14, 2.459, (1.8138, 45.54)),
    (-23.271, 0.5, None),
    (-69.092, 0.6, (1.883, 40.79)),  # 5
    (9.582, 2.052, None),
    (-16.522, 0.6, (1.48749, 70.44)),
    (10.96, 1.641, (1.84666, 23.82)),
    (213.465, 26.788, None),
    (INF, 0.0, None),  # 10
    (INF, 0.6, None),  # 11: stop
    (7.725, 4.401, (1.53573, 67.42)),
    (-182.363, 0.102, None),
    (21.482, 3.203, (1.497, 81.61)),
    (-13.529, 0.199, None),  # 15
    (-11.093, 1.565, (1.86769, 31.55)),
    (47.544, 5.5, None),
    (6.395, 2.011, (1.84666, 23.82)),
    (5.394, 2.303, None),
    (-10.677, 0.7, (1.86102, 28.65)),  # 20
    (-22.078, 1.162, None),
    (88.967, 6.042, (1.53048, 55.72)),
    (-6.561, 3.902, None),
    (INF, 0.8, (1.54426, 69.6)),
    (INF, 0.1, None),  # 25
    (INF, 0.8, (1.5168, 64.2)),
    (INF, 0.3707, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7382548B2/example-2")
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
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
