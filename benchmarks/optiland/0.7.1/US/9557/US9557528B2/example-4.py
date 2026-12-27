"""US9557528B2/example-4: miniature camera lens, 5 elements, 6.34 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 6.34 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1
    (4.823, 1.02, (1.5447, 56.2)),
    (22.519, 0.1, None),
    (26.718, 0.5, (1.6347, 23.9)),
    (7.373, 0.1, None),  # 5
    (8.576, 1.06, (1.5447, 56.2)),
    (-20.787, 0.12, None),
    (INF, 0.54, None),  # 8: stop
    (-215.025, 1.81, (1.5447, 56.2)),
    (-3.552, 0.1, None),  # 10
    (-3.125, 0.48, (1.6347, 23.9)),
    (-4.964, 1.28, None),
    (INF, 0.3, (1.5163, 64.1)),
    (INF, 2.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.98021, -1.355e-03, -2.1549e-04, -1.1299e-05, 1.5262e-07, 1.664e-08),
    3: (-47.977, -1.0976e-03, 1.0689e-04, -5.6468e-07, -1.5273e-06, 2.4576e-08),
    4: (25.389, 2.9782e-04, -2.0468e-04, -1.9191e-07, 4.278e-06, -1.3211e-07),
    5: (2.0238, 1.055e-04, -1.7248e-04, 3.4116e-05, -1.0149e-05, 1.3595e-06),
    6: (11.217, 5.1395e-04, 1.1592e-03, -2.1566e-06, -5.9504e-06, 0.0),
    7: (-18.723, 2.3481e-03, 7.8826e-04, -3.812e-05, 4.3611e-06, 0.0),
    9: (50.0, -3.7361e-03, -3.9584e-04, -5.0882e-04, 1.756e-04, -4.6005e-05),
    10: (0.66095, -2.2804e-03, 4.4448e-04, -4.0727e-05, 7.6468e-06, -2.5651e-06),
    11: (-1.1279, 4.9302e-03, -1.2008e-04, 8.3824e-06, 7.823e-08, 8.0519e-07),
    12: (-5.9055, 4.4021e-03, -1.0967e-04, -1.7941e-05, 2.9445e-06, -2.018e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557528B2/example-4")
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
