"""US9563043B2/example-1: zoom lens, 13 elements, 6.17 to 41.54 mm, f/2 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d20, d22, d28
    1: (6.17, 2.0, 0.46, 19.07, 3.7, 5.53, 0.436863),
    2: (16.0, 3.1, 10.95, 5.98, 5.51, 10.09, 0.485608),
    3: (41.54, 4.1, 21.98, 2.02, 19.07, 5.77, 0.586234),
}

ASPHERES = {  # surface: K, A4, A6
    6: (0.0, -7.104e-05, 2.104e-07),
    7: (-0.6559, 8.035e-05, 0.0),
    13: (-0.0276, -7.996e-05, 0.0),
    14: (0.0, 1.092e-04, 0.0),
    24: (0.0, 3.729e-04, -7.079e-06),
}  # fmt: skip


def rows(d5, d11, d20, d22, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (40.0406, 1.0, (1.84666, 23.8)),  # 1
        (28.1663, 3.2, (1.603, 65.4)),
        (95.7899, 0.1, None),
        (27.917, 2.8, (1.59319, 67.9)),
        (95.781, d5, None),  # 5
        (48.205, 1.1, (1.85135, 40.1)),
        (5.9983, 5.2, None),
        (-18.5, 0.9, (1.603, 65.4)),
        (59.7963, 0.1, None),
        (20.4465, 1.9, (1.92286, 20.9)),  # 10
        (-459.923, d11, None),
        (INF, 0.7, None),  # 12: stop
        (10.1948, 2.55, (1.6935, 53.2)),
        (-35.4141, 0.5, None),
        (9.1807, 2.0, (1.603, 65.4)),  # 15
        (132.3288, 0.6, (1.74951, 35.3)),
        (6.8378, 1.35, None),
        (-31.9343, 0.6, (1.74951, 35.3)),
        (7.5503, 2.6, (1.48749, 70.3)),
        (-10.2389, d20, None),  # 20
        (13.7079, 2.1, (1.49782, 82.6)),
        (104.3223, d22, None),
        (-167.65, 1.2, (1.53153, 56)),
        (-33.3219, 0.5, None),
        (INF, 0.5, (1.5168, 63.9)),  # 25
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 63.9)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9563043B2/example-1")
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
