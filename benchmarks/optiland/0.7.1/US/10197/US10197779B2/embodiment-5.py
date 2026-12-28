"""US10197779B2/embodiment-5: wide-angle lens, 10 elements, 2.02 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 2.02 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.144, 1.2, (1.804, 46.6)),  # 1
    (11.653, 5.21, None),
    (13.855, 0.7, (1.91082, 35.3)),
    (6.859, 4.19, None),
    (73.515, 0.5, (1.738, 32.3)),  # 5
    (5.907, 2.74, None),
    (-19.819, 0.45, (1.59522, 67.7)),
    (9.142, 1.38, None),
    (14.767, 0.45, (1.95906, 17.5)),
    (7.462, 4.52, (2.00069, 25.5)),  # 10
    (-13.22, 6.79, None),
    (INF, 1.4, None),  # 12: stop
    (6.32, 1.45, (1.4971, 81.6)),
    (-13.855, 0.1, None),
    (66.768, 1.14, (1.48749, 70.2)),  # 15
    (-5.178, 0.45, (1.85478, 24.8)),
    (23.099, 3.69, None),
    (13.935, 3.98, (1.55332, 71.7)),
    (-4.756, 1.2, None),
    (INF, 1.5, (1.5163, 64.1)),  # 20
    (INF, 2.28, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.432378, 2.29819e-03, 3.0757e-04, 4.46609e-05, -7.05731e-06),
    14: (2.72506, 3.06342e-03, 5.10637e-04, 0.0, 0.0),
    18: (-3.04798, -6.21861e-04, 2.90573e-05, 1.09122e-06, -3.89032e-08),
    19: (-3.38885, -1.43938e-03, 5.31066e-05, 2.37243e-07, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10197779B2/embodiment-5")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
