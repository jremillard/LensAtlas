"""US10197780B2/data-5: zoom lens, 15 elements, 10.31 to 201.07 mm, f/3.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d7, d13, d15, d16, d19, d25
    1: (10.31, 3.61, 0.87, 10.99, 58.36, 13.75, 17.24, 4.43),
    2: (61.89, 3.61, 41.58, 5.95, 2.81, 14.6, 15.72, 24.97),
    3: (201.07, 3.61, 51.76, 1.49, 1.11, 2.32, 3.0, 45.94),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-13.3698, 7.42946e-06, -8.57142e-08, -4.61911e-11),
    13: (241.634, 2.49801e-05, -1.2893e-07, -2.7181e-11),
    14: (36.994, -1.22378e-05, -1.37613e-08, -2.29172e-10),
    15: (-781.325, -1.3386e-05, -1.25441e-08, -1.57233e-10),
    20: (0.469045, -7.13347e-06, -1.55786e-08, -6.16238e-11),
    24: (0.165915, -3.14013e-05, -1.25096e-08, -1.10245e-10),
}  # fmt: skip


def rows(d7, d13, d15, d16, d19, d25):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (202.557, 2.98, (1.883, 40.8)),  # 1
        (78.264, 23.32, (1.497, 81.5)),
        (-561.279, 1.19, None),
        (85.73, 7.92, (1.497, 81.5)),
        (450.175, 1.11, None),  # 5
        (62.379, 7.15, (1.497, 81.5)),
        (337.615, d7, None),
        (263.8, 1.1, (1.7725, 49.6)),
        (20.238, 9.32, None),
        (-342.665, 1.17, (1.43875, 94.9)),  # 10
        (53.483, 5.69, None),
        (-38.19, 1.52, (1.43875, 94.9)),
        (250.051, d13, None),
        (121.858, 2.63, (1.95906, 17.5)),
        (-264.222, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (-36.315, 1.49, (1.83481, 42.7)),
        (-80.921, 1.49, (1.71999, 50.2)),
        (-73.468, d19, None),
        (22.716, 5.59, (1.713, 53.9)),  # 20
        (111.08, 5.59, None),
        (213.598, 1.19, (1.801, 35)),
        (19.844, 0.63, None),
        (18.543, 5.05, (1.43875, 94.9)),
        (-40.302, d25, None),  # 25
        (50.377, 2.31, (1.734, 51.5)),
        (237.179, 1.42, (1.497, 81.5)),
        (144.761, 30.0, None),
        (INF, 1.8, (1.51633, 64.1)),
        (INF, 9.11, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10197780B2/data-5")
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
print(json.dumps(out))
