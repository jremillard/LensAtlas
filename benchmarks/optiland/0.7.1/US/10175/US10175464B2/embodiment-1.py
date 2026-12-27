"""US10175464B2/embodiment-1: zoom lens, 11 elements, 15.45 to 43.66 mm, f/3.55 to 6.44. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d14, d17, d19
    1: (15.45, 3.55, 24.71, 1.0, 6.45, 1.73),
    2: (27.69, 4.74, 8.18, 2.45, 4.99, 10.94),
    3: (43.66, 6.44, 1.12, 3.36, 4.09, 23.65),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -3.78582e-05, 5.37905e-07, -5.04609e-09, 2.55009e-11, -5.86232e-14),
    4: (0.0, -6.0992e-05, 4.97325e-07, -6.17039e-09, 3.51824e-11, -1.05215e-13),
    13: (0.0, -1.05211e-04, -7.51239e-07, -1.59107e-08, 0.0, 0.0),
    18: (0.0, -4.49801e-04, 9.96347e-06, -3.67378e-07, 4.59367e-09, 3.77288e-11),
    19: (0.0, -2.25814e-04, 5.01006e-06, -9.37488e-08, 1.0077e-09, 4.04325e-12),
}  # fmt: skip


def rows(d6, d14, d17, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (74.24, 1.1, (1.7725, 49.6)),  # 1
        (13.575, 5.43, None),
        (90.868, 2.11, (1.52996, 55.8)),
        (28.303, 0.2, None),
        (25.31, 3.76, (1.84666, 23.9)),  # 5
        (56.582, d6, None),
        (806.621, 1.76, (1.48749, 70.2)),
        (-29.802, 0.8, None),
        (10.514, 3.32, (1.60311, 60.6)),
        (-147.363, 0.5, (1.90366, 31.3)),  # 10
        (23.292, 2.69, None),
        (INF, 2.02, None),  # 12: stop
        (14.472, 1.88, (1.58313, 59.4)),
        (354.388, d14, None),
        (41.527, 0.62, (1.7, 48.1)),  # 15
        (8.797, 1.29, (1.53775, 74.7)),
        (13.459, d17, None),
        (-11.998, 1.86, (1.52996, 55.8)),
        (-16.16, d19, None),
        (-58.903, 3.84, (1.58913, 61.1)),  # 20
        (-22.779, 11.05, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10175464B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
