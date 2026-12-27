"""US10921569B2/data-2: zoom lens, 13 elements, 9.06 to 30.07 mm, f/1.65 to 2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d3, d11, d17, d19, d21, d25
    1: (9.06, 1.65, 0.4, 12.43, 6.56, 5.37, 4.31, 4.03),
    2: (16.51, 2.3, 2.24, 3.99, 5.79, 7.95, 12.33, 3.03),
    3: (30.07, 2.47, 11.68, 0.6, 6.97, 10.01, 15.0, 4.53),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -2.43836e-05, 2.50391e-07, -7.76861e-09),
    13: (0.0, -3.99881e-05, 2.05742e-07, -2.32036e-09),
    14: (0.0, 5.75784e-05, 3.95647e-08, -1.91424e-09),
    20: (0.0, 1.17038e-06, -1.22147e-08, 1.04647e-10),
    24: (0.0, -5.49448e-05, 1.69766e-07, -1.57534e-09),
}  # fmt: skip


def rows(d3, d11, d17, d19, d21, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (30.548, 0.9, (1.95906, 17.5)),  # 1
        (20.972, 4.7, (1.883, 40.8)),
        (151.994, d3, None),
        (49.372, 0.75, (1.85135, 40.1)),
        (8.655, 4.0, None),  # 5
        (-27.602, 0.55, (1.883, 40.8)),
        (28.418, 0.05, None),
        (21.126, 1.9, (1.89286, 20.4)),
        (-49.015, 1.1, None),
        (-13.19, 0.5, (1.883, 40.8)),  # 10
        (-26.015, d11, None),
        (INF, 0.25, None),  # 12: stop
        (15.611, 3.35, (1.85135, 40.1)),
        (-40.367, 0.05, None),
        (19.822, 2.25, (1.59282, 68.6)),  # 15
        (-130.985, 0.45, (1.85478, 24.8)),
        (11.816, d17, None),
        (68.218, 2.62, (1.6516, 58.5)),
        (-19.995, d19, None),
        (34.953, 2.0, (1.4971, 81.6)),  # 20
        (-150.476, d21, None),
        (-49.152, 0.55, (1.89286, 20.4)),
        (20.822, 0.1, None),
        (15.136, 3.1, (1.85135, 40.1)),
        (265.261, d25, None),  # 25
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 0.88, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10921569B2/data-2")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
print(json.dumps(out))
