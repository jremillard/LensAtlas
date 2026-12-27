"""US9081166B2/embodiment-5: camera lens, 9 elements, 1 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.5701, 0.0929, (1.7725, 49.6)),  # 1
    (1.1899, 0.0819, None),
    (0.532, 0.0242, (1.72825, 28.3)),
    (0.297, 0.1492, (1.55332, 71.7)),
    (0.9675, 0.0606, None),  # 5
    (INF, 0.0242, None),  # 6: stop
    (1.454, 0.0145, (1.48749, 70.4)),
    (0.3517, 0.1685, None),
    (0.5641, 0.0457, (1.7725, 49.5)),
    (42.1636, 0.0303, None),  # 10
    (-1.722, 0.0145, (1.684, 31.3)),
    (0.5278, 0.0531, None),
    (0.4137, 0.0848, (1.48749, 70.4)),
    (0.6654, 0.0369, None),
    (0.8064, 0.0581, (2.001, 29.1)),  # 15
    (-1.5372, 0.1268, None),
    (-0.3589, 0.0145, (1.84666, 23.8)),
    (-0.9305, 0.171498, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 1.16534e+00, 5.62977e-01, 2.56569e+01, 0.0),
    9: (0.0, 5.13449e-01, 2.94646e+01, -3.48257e+02, 1.8606e+03),
    10: (0.0, 1.88801e+00, 0.0, 0.0, 0.0),
    12: (0.0, -3.46522e+00, 1.75023e+01, -3.3094e+02, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9081166B2/embodiment-5")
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
