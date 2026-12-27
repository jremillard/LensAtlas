"""US9081166B2/embodiment-2: camera lens, 11 elements, 1 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1 / 1.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.796, 0.0842, (1.84666, 23.8)),  # 1
    (2.2281, 0.0366, None),
    (0.7918, 0.1005, (1.48749, 70.4)),
    (13.996, 0.0371, None),
    (-38.111, 0.0303, (1.84666, 23.8)),  # 5
    (0.6371, 0.0811, None),
    (0.5609, 0.0182, (1.84666, 23.8)),
    (0.3251, 0.1572, (1.80139, 45.4)),
    (2.0773, 0.0455, None),
    (INF, 0.0242, None),  # 10: stop
    (3.8409, 0.0194, (1.7433, 49.2)),
    (0.4289, 0.1556, None),
    (0.6883, 0.0485, (1.80139, 45.4)),
    (6.9878, 0.0242, None),
    (2.8852, 0.0145, (1.69895, 30)),  # 15
    (0.544, 0.0063, None),
    (0.5457, 0.1803, (1.80139, 45.4)),
    (3.8031, 0.0468, None),
    (0.7485, 0.0461, (1.92286, 20.9)),
    (-10.2328, 0.1262, None),  # 20
    (-0.3464, 0.0145, (1.92286, 20.9)),
    (-1.0401, 0.157471, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 6.95589e-01, 3.6728e-01, -2.13614e+00, 0.0),
    13: (0.0, -1.21486e+00, 1.97963e+01, -2.56762e+02, 9.39802e+02),
    17: (0.0, 2.83045e+00, -1.90029e+01, 2.08845e+02, -6.69473e+02),
    18: (0.0, -3.17054e-01, -1.971e+01, 1.07629e+02, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9081166B2/embodiment-2")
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
