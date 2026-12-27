"""US10241307B2/example-6: telephoto lens, 19 elements, 394.97 mm, f/4.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 394.97 / 4.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (168.991, 13.0, (1.48749, 70.23)),  # 1
    (9000.0, 1.39, None),
    (65.865, 19.4, (1.43875, 94.66)),
    (419.394, 16.3, None),
    (172.634, 3.4, (1.757, 47.82)),  # 5
    (43.573, 15.0, (1.43875, 94.66)),
    (270.883, 1.76, None),
    (58.037, 11.0, (1.43875, 94.66)),
    (250.512, 3.0, (1.6968, 55.53)),
    (66.882, 21.4, None),  # 10
    (291.719, 8.0, (1.74077, 27.79)),
    (-49.999, 1.7, (1.90366, 31.32)),
    (-544.576, 8.37, None),
    (INF, 17.0, None),  # 14: stop
    (229.161, 2.1, (1.8081, 22.76)),  # 15
    (-88.588, 0.85, (1.83481, 42.73)),
    (38.358, 30.38, None),
    (30.771, 1.0, (1.92286, 20.88)),
    (23.463, 5.0, (1.48749, 70.23)),
    (-115.701, 3.6, None),  # 20
    (204.342, 3.0, (1.8081, 22.76)),
    (-38.091, 0.9, (1.734, 51.47)),
    (23.848, 3.82, None),
    (-49.321, 0.9, (1.755, 52.32)),
    (62.836, 3.3, None),  # 25
    (53.599, 7.08, (1.69895, 30.13)),
    (-33.176, 2.2, (1.92286, 20.88)),
    (-77.635, 0.2, None),
    (57.993, 8.2, (1.738, 32.26)),
    (-32.242, 2.3, (1.94595, 17.98)),  # 30
    (-83.902, 38.08, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 9.6119e-08, -5.5123e-12, 2.6701e-16, 1.0015e-20),
    7: (0.0, 1.2562e-11, -9.9e-13, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10241307B2/example-6")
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
