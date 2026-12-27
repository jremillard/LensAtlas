"""US10656384B2/embodiment-5: miniature camera lens, 6 elements, 3.099 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.099 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.275, 0.5, (1.806, 40.93)),  # 1
    (4.295, 0.975, None),
    (6.53, 1.543, (1.651, 21.51)),
    (2.685, 2.73, None),
    (13.808, 4.2, (1.801, 34.97)),  # 5
    (-7.052, 0.781, None),
    (INF, 3.772, None),  # 7: stop
    (8.723, 1.885, (1.535, 56.12)),
    (-4.376, 0.05, None),
    (-5.417, 0.75, (1.651, 21.51)),  # 10
    (7.278, 0.05, None),
    (5.946, 1.984, (1.535, 56.12)),
    (-6.308, 3.57, None),
    (INF, 0.71, (1.517, 64.17)),
    (INF, -0.007322, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-3.952082, 6.436711e-03, -4.09e-04, 1.66e-05, -5.35e-07),
    4: (-0.670741, 8.8735e-03, -7.72e-04, -1.05e-05, -1.05e-07),
    8: (0.0, -1.54e-05, 4.286e-04, -1.36e-04, 0.0),
    9: (-2.772091, -3.227e-03, -3.44e-04, 3.05e-05, 0.0),
    10: (0.636053, -2.407e-03, -1.85e-04, 1.215e-04, 0.0),
    11: (-2.163589, 1.3969e-03, 8.48e-05, -9.67e-07, 0.0),
    12: (1.912412, 6.602e-04, -2.08e-04, 0.0, 0.0),
    13: (-1.357917, 1.5171e-03, 1.289e-04, 1.03e-05, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10656384B2/embodiment-5")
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
