"""US10241306B2/example-8: telephoto lens, 18 elements, 489.99 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 489.99 / 4.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (207.585, 13.0, (1.48749, 70.23)),  # 1
    (1550.011, 47.0, None),
    (83.672, 19.7, (1.43875, 94.66)),
    (561.585, 24.34, None),
    (215.802, 3.588, (1.6968, 55.53)),  # 5
    (52.249, 17.0, (1.43875, 94.66)),
    (1149.881, 1.115, None),
    (83.478, 14.5, (1.43875, 94.66)),
    (-135.67, 2.8, (1.7725, 49.6)),
    (108.163, 45.091, None),  # 10
    (201.384, 7.0, (1.71736, 29.52)),
    (-874.411, 9.753, None),
    (INF, 19.0, None),  # 13: stop
    (-230.408, 2.2, (1.63493, 23.9)),
    (-73.008, 0.349, None),  # 15
    (-68.28, 1.0, (1.53071, 55.69)),
    (30.624, 28.21, None),
    (31.232, 1.0, (1.92286, 20.88)),
    (25.271, 5.0, (1.48749, 70.23)),
    (-195.708, 3.6, None),  # 20
    (86.152, 3.669, (1.8081, 22.76)),
    (-43.751, 0.9, (1.741, 52.64)),
    (26.477, 3.883, None),
    (-50.133, 0.9, (1.83481, 42.73)),
    (60.796, 3.3, None),  # 25
    (53.028, 6.7, (1.68893, 31.07)),
    (-28.074, 2.5, (1.92286, 20.88)),
    (-64.741, 3.486, None),
    (61.094, 11.0, (1.62004, 36.26)),
    (-30.502, 2.5, (1.92286, 20.88)),  # 30
    (-64.979, 34.595784, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, -1.9239e-06, -2.5932e-09, 1.278e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10241306B2/example-8")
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
