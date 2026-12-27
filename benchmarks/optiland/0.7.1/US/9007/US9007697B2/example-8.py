"""US9007697B2/example-8: zoom lens, 6 elements, 6.87 to 19.44 mm, f/3.91 to 6.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d11
    1: (6.87, 3.91, 18.32, 8.57),
    2: (19.44, 6.19, 2.1, 22.41),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-8.1164362, 2.6929571e-03, -4.1477171e-04, 1.1209763e-04, 2.3721969e-05, -1.2190763e-05, -1.510678e-06, 7.0067013e-07, 1.7288758e-08, -1.8457994e-08, 1.2893764e-09),
    2: (-0.3279352, 9.6824859e-04, 1.8887758e-03, -1.1313039e-03, 4.1219549e-04, -6.2870121e-05, -2.2817305e-06, 7.1253827e-07, 7.4891059e-08, 1.5400707e-08, -4.662492e-09),
    4: (-0.9620988, 1.7923203e-04, -6.4318302e-04, 4.1339259e-04, -1.2542582e-04, 4.4722605e-06, 3.9266356e-06, -2.3023798e-07, -4.9930149e-08, -9.3670858e-09, 2.124739e-09),
    6: (-7.3086236, -6.8201615e-04, 2.9473576e-03, -1.2731036e-03, 2.8853474e-04, 4.0347536e-05, -8.7621366e-06, -1.3098291e-05, 3.0558e-06, 0.0, 0.0),
    8: (-10.7297025, 2.8627167e-03, -1.2864068e-03, 9.5589613e-04, -4.2569003e-04, -1.3836245e-04, 1.2429741e-05, 3.7728395e-05, -6.6240394e-06, 0.0, 0.0),
    9: (-2.3721126, 2.8256993e-03, 8.1929015e-04, 1.7509953e-04, -5.1889438e-04, -5.9602836e-05, 2.8085048e-05, 1.9746133e-05, -1.9771091e-06, 0.0, 0.0),
    10: (-1.6225262, 3.0606997e-03, -7.1256446e-05, -2.329806e-04, -1.3454034e-05, -1.242319e-05, -3.407606e-06, -3.6503543e-06, 4.0759943e-06, 0.0, 0.0),
    11: (-2.5218459, 2.9863925e-03, -1.3693416e-03, 1.5896493e-04, 4.2436758e-06, -2.156141e-05, -5.7011493e-06, 1.4337474e-06, 1.4707469e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (-38.0636, 1.5, (1.53389, 56)),  # 1
        (5.6, 2.6, None),
        (9.0413, 2.2, (1.63355, 23.6)),
        (15.8402, d4, None),
        (INF, 0.4, None),  # 5: stop
        (7.6194, 2.8, (1.53389, 56)),
        (-10.1927, 0.23, None),
        (-85.4094, 0.83, (1.63355, 23.6)),
        (10.0, 2.92, None),
        (-12.2543, 1.3, (1.53389, 56)),  # 10
        (-7.8625, d11, None),
        (70.0, 1.5, (1.53389, 56)),
        (-70.0, 2.0, None),
        (INF, 0.8, (1.5168, 64.2)),
        (INF, 3.01, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9007697B2/example-8")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
