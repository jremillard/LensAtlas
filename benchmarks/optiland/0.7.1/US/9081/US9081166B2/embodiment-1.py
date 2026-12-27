"""US9081166B2/embodiment-1: camera lens, 10 elements, 1 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 1.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.7364, 0.0457, (1.84666, 23.8)),  # 1
    (1.1862, 0.0036, None),
    (0.5185, 0.1121, (1.713, 53.9)),
    (2.4557, 0.0718, None),
    (2.6224, 0.0182, (1.84666, 23.8)),  # 5
    (0.3451, 0.0932, (1.58699, 59.5)),
    (1.9898, 0.0437, None),
    (INF, 0.0242, None),  # 8: stop
    (2.5203, 0.0194, (1.7433, 49.2)),
    (0.3778, 0.1341, None),  # 10
    (0.5381, 0.0561, (1.76801, 49.2)),
    (-5.6426, 0.0294, None),
    (-3.2784, 0.052, (1.76182, 26.6)),
    (0.9375, 0.0162, None),
    (-121.726, 0.043, (1.76801, 49.2)),  # 15
    (-1.0302, 0.0592, None),
    (0.5977, 0.0461, (1.92286, 20.9)),
    (2.3513, 0.1298, None),
    (-0.2876, 0.0145, (1.69895, 30)),
    (-0.6291, 0.199764, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 1.89214e+00, -9.00977e-01, 2.07279e+01, 0.0),
    11: (0.0, 4.3589e-01, -1.71833e+01, 3.53203e+01, -2.2045e+03),
    12: (0.0, 2.29105e+00, -3.77847e+01, 3.00788e+02, -2.469e+03),
    15: (0.0, 1.18022e+01, -5.84875e+01, 6.47057e+02, 1.16652e+03),
    16: (0.0, 6.48047e+00, -4.96636e+01, 4.46478e+02, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9081166B2/embodiment-1")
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
