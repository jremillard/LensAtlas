"""US7911708B2/example-5: telephoto lens, 10 elements, 5.2 mm, f/3.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 5.2 / 3.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (20.9332, 0.8, (1.90366, 31.31)),  # 1
    (15.6096, 3.4, (1.603, 65.47)),
    (132.9284, 0.7281, None),
    (21.5411, 0.7, (1.85135, 40.1)),
    (4.8, 3.0, None),  # 5
    (-6.6897, 0.6, (1.755, 52.29)),
    (17.5831, 0.3, None),
    (7.1922, 1.4, (1.82114, 24.06)),
    (148.9436, 8.17997, None),
    (INF, 0.3, None),  # 10: stop
    (5.2502, 1.5, (1.76802, 49.23)),
    (12.4615, 0.1, None),
    (6.7844, 0.8, (2.00069, 25.46)),
    (3.2207, 2.9, (1.6172, 54)),
    (-20.3248, 0.3, None),  # 15
    (INF, 0.7, None),
    (13.8399, 0.6, (1.883, 40.77)),
    (6.8992, 2.87007, None),
    (11.2782, 1.1, (1.5168, 64.12)),
    (35.2359, 3.1377, None),  # 20
    (INF, 0.8, (1.5168, 64.12)),
    (INF, 0.5, None),
    (INF, 0.5, (1.5168, 64.12)),
    (INF, 0.702422, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (13.5658, 2.5283e-04, -2.7878e-06, 0.0, 0.0),
    9: (-100.0, 9.908e-04, 5.5015e-05, -5.4492e-06, 2.5552e-07),
    11: (-0.4153, 6.8233e-05, 1.6396e-05, 0.0, 0.0),
    15: (-100.0, 2.6235e-04, 1.6656e-04, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7911708B2/example-5")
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
