"""US8081392B2/example-3: zoom lens, 18 elements, 22.08 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19
EPD = 22.08 / 2.04

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    9: (0.0, 2.33955e-05, -1.46412e-07, 5.37937e-10, -1.32462e-12),
    10: (0.0, 7.38718e-06, -1.66142e-07, 3.75503e-10, -1.27423e-12),
    33: (0.0, -1.05652e-05, 6.57981e-10, 4.92273e-11, -8.47219e-14),
    34: (0.0, 4.57324e-06, -1.30667e-08, 5.78315e-11, -9.06114e-14),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (388.432, 2.63, (1.84666, 23.78)),  # 1
    (116.328, 0.19, None),
    (120.478, 6.23, (1.7725, 49.6)),
    (INF, 0.2, None),
    (55.418, 6.31, (1.7725, 49.6)),  # 5
    (106.616, 9.28, None),
    (58.092, 2.01, (1.883, 40.76)),
    (15.659, 8.62, None),
    (499.999, 1.92, (1.58253, 59.32)),
    (31.329, 6.88, None),  # 10
    (-22.54, 1.62, (1.48749, 70.23)),
    (-34.382, 0.15, None),
    (109.408, 4.13, (1.84666, 23.78)),
    (-52.304, 6.2, None),
    (-53.386, 1.61, (1.62004, 36.26)),  # 15
    (90.446, 0.15, None),
    (74.131, 2.68, (1.7859, 44.2)),
    (577.522, 11.81, None),
    (INF, 1.7, None),  # 19: stop
    (54.962, 2.98, (1.6398, 34.46)),  # 20
    (477.175, 0.15, None),
    (44.882, 3.94, (1.6228, 57.05)),
    (-400.001, 9.25, None),
    (-37.96, 1.79, (1.57501, 41.5)),
    (-300, 0.15, None),  # 25
    (90.287, 3.53, (1.497, 81.54)),
    (-67.879, 0.29, None),
    (-1026.371, 1.6, (1.68893, 31.08)),
    (21.042, 7.45, (1.43875, 94.93)),
    (-44.725, 0.17, None),  # 30
    (-40.315, 1.59, (1.90366, 31.31)),
    (-1452.783, 0.15, None),
    (45.448, 7.46, (1.4964, 81.24)),
    (-36.32, 0.15, None),
    (-2245.818, 2.9, (1.63494, 23.22)),  # 35
    (-56.553, 41.71, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8081392B2/example-3")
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
