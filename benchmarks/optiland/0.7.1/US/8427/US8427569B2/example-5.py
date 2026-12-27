"""US8427569B2/example-5: miniature camera lens, 5 elements, 5.31 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.31 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.08, 0.92, (1.5891, 61.1)),  # 1
    (-19.374, 0.03, None),
    (INF, 0.07, None),  # 3: stop
    (10.834, 0.3, (1.632, 23.4)),
    (2.647, 0.52, None),  # 5
    (-3.96, 0.49, (1.583, 30)),
    (-3.278, 0.5, None),
    (-4.546, 0.85, (1.5447, 56.2)),
    (-2.015, 0.74, None),
    (-4.033, 0.5, (1.5447, 56.2)),  # 10
    (3.565, 0.6, None),
    (INF, 0.15, (1.5163, 64.1)),
    (INF, 0.328016, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.011341, -6.1902e-03, -1.8797e-03, -4.3872e-03, 8.0988e-04, 3.3843e-04, -6.8958e-04),
    2: (30.0, -7.476e-03, 1.9458e-03, -2.1306e-04, -6.3155e-03, -2.6654e-03, 2.1493e-03),
    4: (30.0, -4.0856e-04, 3.6637e-02, -2.0027e-02, 1.3836e-03, -3.2676e-03, 7.3296e-05),
    5: (-1.4484, 2.5927e-02, 4.6724e-02, -1.8136e-02, 1.8011e-02, -7.8087e-03, 2.9395e-04),
    6: (-4.1502, -3.9354e-02, 7.8876e-03, 1.7539e-02, 8.4865e-04, -3.6872e-03, 2.9159e-03),
    7: (-1.2813, -1.3758e-02, 5.3762e-03, 3.8944e-03, 1.4077e-03, 2.9753e-05, -4.1054e-04),
    8: (-10.909, -7.9294e-03, -4.648e-04, 4.2122e-04, -3.2719e-06, -7.1697e-06, 6.2492e-06),
    9: (-5.3073, -3.1125e-02, 1.1291e-02, -2.3761e-03, 2.9418e-04, -2.0198e-06, -4.0849e-07),
    10: (-3.8554, -3.6045e-02, 9.0364e-03, -4.1276e-04, -1.4394e-04, 2.7236e-05, -1.4636e-06),
    11: (-23.488, -2.7845e-02, 5.0532e-03, -7.1653e-04, 6.2568e-05, -3.8441e-06, 1.4353e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8427569B2/example-5")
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
