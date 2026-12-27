"""US9081166B2/embodiment-3: camera lens, 11 elements, 1 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1 / 1.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.6437, 0.1991, (1.713, 53.9)),  # 1
    (4.8713, 0.1107, None),
    (1.1959, 0.0303, (1.757, 47.7)),
    (2.2031, 0.0012, (1.52184, 52.1)),
    (2.7374, 0.0652, None),  # 5
    (-3.192, 0.0182, (1.90366, 31.3)),
    (0.4635, 0.1269, (1.62041, 60.3)),
    (-1.4086, -0.0063, None),
    (INF, 0.0242, None),  # 9: stop
    (6.6732, 0.0194, (1.713, 53.9)),  # 10
    (0.4848, 0.1725, None),
    (0.5697, 0.0592, (1.80139, 45.4)),
    (10.2487, 0.0246, None),
    (-3.9939, 0.0145, (1.69895, 30)),
    (0.7777, 0.0638, None),  # 15
    (0.7264, 0.0758, (1.62262, 58.2)),
    (-0.9939, 0.1114, None),
    (0.9111, 0.031, (2.001, 29.1)),
    (4.5047, 0.1006, None),
    (-0.3324, 0.0145, (1.53172, 48.8)),  # 20
    (2.2687, 0.149393, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 1.29038e+00, -1.61668e+00, 1.54259e+01, 8.31017e+00),
    12: (0.0, 1.81413e+00, 6.17009e+00, -1.06518e+01, -3.34452e+02),
    13: (0.0, 3.16602e+00, 0.0, 0.0, 0.0),
    16: (0.0, 2.99114e+00, -1.05307e+01, 1.38336e+02, -1.03341e+03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9081166B2/embodiment-3")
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
