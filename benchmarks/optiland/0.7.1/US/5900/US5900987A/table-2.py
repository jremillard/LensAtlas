"""US5900987A/table-2: projection lens, 11 elements, 65 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 65 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14
    3: (0.0, -1.8472e-06, 1.7951e-09, 3.8227e-12, -6.4936e-15, -1.6112e-19, -2.0328e-21),
    4: (-6.0, -3.0348e-09, 1.2372e-08, -2.6347e-12, 1.2805e-14, -4.2741e-18, -7.2023e-20),
    5: (0.0, 5.5142e-06, 2.3098e-08, -7.8388e-11, 4.4028e-13, -1.107e-15, 1.1697e-18),
    16: (0.0, 1.5173e-06, 1.487e-09, -1.2077e-11, 5.8468e-14, -1.2585e-16, 9.5929e-20),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (132.2623, 12.2, (1.607385, 56.713892)),  # 1
    (-151.0216, 0.85, None),
    (72.4851, 6.78, (1.491756, 57.44)),
    (78.8335, 5.97, None),
    (171.1424, 5.0, (1.491756, 57.44)),  # 5
    (91.0328, 7.0, None),
    (-38.034, 2.64, (1.806105, 40.734353)),
    (38.034, 1.7, None),
    (47.8102, 5.0, (1.846663, 23.784819)),
    (293.4792, 39.546, None),  # 10
    (INF, 2.0, None),  # 11: stop
    (-124.3987, 2.7, (1.784715, 25.704276)),
    (-197.7516, 4.7, (1.487489, 70.441164)),
    (-53.0339, 0.2, None),
    (41.2885, 4.22, (1.491756, 57.44)),  # 15
    (49.1002, 40.32, None),
    (INF, 25.27, None),
    (1596.4179, 3.5, (1.846663, 23.784819)),
    (132.5951, 12.22, (1.487489, 70.441164)),
    (-84.0672, 0.2, None),  # 20
    (134.8605, 7.42, (1.696802, 55.459694)),
    (-302.4425, 23.024, None),
    (INF, 102.5, (1.516798, 64.198258)),
    (INF, 0.2, None),
    (INF, 3.0, (1.508471, 61.266087)),  # 25
    (INF, 9.999, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5900987A/table-2")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
