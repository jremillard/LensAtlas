"""US12607826B2/example-3: wide-angle lens, 12 elements, 4.75 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 4.75 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (30.693, 1.75, (2.001, 29.1)),  # 1
    (10.349, 6.11, None),
    (13.633, 0.95, (1.95375, 32.3)),
    (9.7, 7.11, None),
    (-14.738, 0.95, (1.883, 40.8)),  # 5
    (46.991, 2.6, None),
    (-30.443, 3.65, (2.00069, 25.5)),
    (-12.138, 0.87, None),
    (-10.704, 1.5, (1.58313, 59.4)),
    (-13.292, 2.0, None),  # 10
    (INF, 13.0, (2.001, 29.1)),
    (INF, 3.0, None),
    (INF, 0.5, None),  # 13: stop
    (25.744, 0.7, (1.90043, 37.4)),
    (10.952, 3.8, (1.54072, 47.2)),  # 15
    (-17.073, 0.25, None),
    (INF, 12.0, (2.001, 29.1)),
    (INF, 2.4, None),
    (15.444, 3.33, (1.43875, 94.7)),
    (-13.632, 0.2, None),  # 20
    (-17.826, 0.85, (1.83481, 42.7)),
    (13.68, 4.08, (1.497, 81.5)),
    (-20.838, 0.3, None),
    (21.402, 0.75, (1.90043, 37.4)),
    (10.309, 6.04, (1.497, 81.5)),  # 25
    (-26.154, 13.51, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 1.30637e-05, -1.6101e-07, 1.57831e-09, -2.84708e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12607826B2/example-3")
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
