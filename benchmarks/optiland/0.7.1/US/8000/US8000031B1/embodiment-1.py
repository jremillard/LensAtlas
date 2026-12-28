"""US8000031B1/embodiment-1: miniature camera lens, 5 elements, 5.27 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.27 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14, A16
    1: (-0.944846, -0.00612422, 0.0147904, -0.0445891, 0.0513289, -0.0363101, 0.0128844, -0.00195891),
    2: (16.6191, 0.000516914, -0.0302068, 0.0229072, -0.0167048, 0.00718879, -0.00199046, 0.000231387),
    3: (-0.370588, 0.00590161, -0.0164397, 0.0111341, -0.000230356, 0.000184235, -0.000319226, 4.41454e-05),
    4: (-0.482706, 0.00454024, 0.00344947, -0.00766245, 0.0110164, -0.00368501, 0.000825925, -7.78207e-05),
    5: (0.266854, -0.0244916, 0.0163026, -0.00814352, 0.00331449, -0.00151862, 0.000201854, -5.38556e-05),
    6: (-0.827535, 0.00723141, 0.00471998, -0.00235653, 0.00106736, -0.000276733, 3.52603e-05, -3.35273e-06),
    7: (2.84625, 0.00236435, -0.00236166, 0.000363705, -4.84099e-05, 5.26448e-06, -4.04873e-07, 1.44468e-08),
    8: (-0.234939, -0.0222567, 0.00600472, -0.00169678, 0.000308879, -3.4197e-05, 2.081e-06, -5.37077e-08),
    9: (-0.844581, -0.096672, 0.0339166, -0.00885182, 0.00155547, -0.000166646, 9.71742e-06, -2.36028e-07),
    10: (-0.976225, -0.127111, 0.0417052, -0.0102076, 0.00160797, -0.000151754, 7.78884e-06, -1.67339e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.44302, 0.855, (1.487, 70.2)),  # 1: stop
    (-13.1461, 0.059, None),
    (3.6011, 0.35, (1.65, 21.4)),
    (2.24307, 1.32, None),
    (-2.14527, 0.785, (1.53, 55.8)),  # 5
    (-1.46146, 0.053, None),
    (8.6382, 0.521, (1.632, 23.4)),
    (4.4953, 0.222, None),
    (2.40276, 0.636, (1.544, 55.9)),
    (1.58981, 0.8, None),  # 10
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.598, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8000031B1/embodiment-1")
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
