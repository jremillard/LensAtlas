"""US7961406B2/embodiment-1: miniature camera lens, 4 elements, 3.21 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.21 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14, A16
    1: (-1.64312, 0.00205983, 0.0438689, -0.301483, 0.0, 0.0, 0.0, 0.0),
    2: (9831.11, -0.0964001, -0.170388, -0.0808614, 0.0, 0.0, 0.0, 0.0),
    4: (-1.31866, -0.0690634, 0.344586, 0.314148, -0.00817877, -1.0563, -2.218, 3.15573),
    5: (-1.39121, 0.0229452, 0.210166, 0.189746, 0.0281916, -0.163917, -0.134014, 0.109975),
    6: (-9.14124, 0.0113156, 0.00118631, -0.000692112, 2.85671e-05, 4.69629e-05, -1.29087e-05, 6.5666e-07),
    7: (-500.0, 0.00659157, -0.000205575, -0.000162252, -0.000127911, -9.41612e-05, -3.51411e-05, -5.8792e-06),
    8: (500.0, -0.0692771, 0.00152196, 0.00336222, 0.000393199, -7.04064e-05, -5.14384e-05, -1.65023e-05),
    9: (-19.4208, -0.0576671, 0.00353287, -0.000238146, -7.71404e-05, 4.28222e-06, 7.17322e-06, 2.06428e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.48741, 0.47, (1.544, 55.9)),  # 1
    (59.7335, 0.03, None),
    (INF, 0.641, None),  # 3: stop
    (-0.78317, 0.35, (1.632, 23.4)),
    (-1.03843, 0.03, None),  # 5
    (4.0675, 0.632, (1.544, 55.9)),
    (-8.3056, 0.341, None),
    (-100, 0.556, (1.632, 23.4)),
    (2.99458, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.209, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7961406B2/embodiment-1")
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
