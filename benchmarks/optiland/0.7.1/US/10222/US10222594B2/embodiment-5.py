"""US10222594B2/embodiment-5: zoom lens, 17 elements, 18.1 to 100 mm, f/3.35 to 5.6. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d24, d27, d29
    1: (18.1, 3.35, 0.73, 22.07, 2.19, 14.32, 1.5),
    2: (44.41, 4.7, 15.44, 8.04, 4.58, 10.21, 17.33),
    3: (100.0, 5.6, 36.74, 3.0, 2.77, 11.26, 27.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -3.92563e-05, -5.42634e-08, 9.79745e-10, -1.69466e-11),
    16: (0.0, 3.96295e-05, -4.82165e-08, 2.47142e-09, -2.63605e-11),
    29: (0.0, -1.74255e-05, -1.3189e-07, 7.00225e-10, -9.96256e-12),
}  # fmt: skip


def rows(d5, d13, d24, d27, d29):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (132.605, 1.6, (1.91082, 35.3)),  # 1
        (58.122, 5.92, (1.497, 81.5)),
        (-244.066, 0.15, None),
        (48.149, 4.75, (1.59522, 67.7)),
        (294.08, d5, None),  # 5
        (65.163, 1.1, (1.95375, 32.3)),
        (13.478, 6.02, None),
        (-31.204, 0.8, (1.7725, 49.6)),
        (55.267, 0.15, None),
        (27.307, 4.51, (1.84666, 23.9)),  # 10
        (-34.858, 1.73, None),
        (-20.085, 0.85, (1.6968, 55.5)),
        (-65.323, d13, None),
        (INF, 1.99, None),  # 14: stop
        (13.29, 4.12, (1.58313, 59.4)),  # 15
        (-69.801, 1.1, None),
        (25.242, 0.74, (1.83481, 42.7)),
        (12.854, 1.29, None),
        (28.547, 0.6, (1.90366, 31.3)),
        (13.758, 2.8, (1.6968, 55.5)),  # 20
        (294.21, 3.1, None),
        (106.272, 3.35, (1.51633, 64.1)),
        (-12.282, 0.78, (2.00069, 25.5)),
        (-16.562, d24, None),
        (38.064, 1.56, (1.89286, 20.4)),  # 25
        (176.176, 0.78, (1.74951, 35.3)),
        (15.663, d27, None),
        (-10.833, 1.8, (1.5316, 55.8)),
        (-14.589, d29, None),
        (-34.238, 1.97, (1.762, 40.1)),  # 30
        (-25.948, 4.85, None),
        (INF, 1.0, (1.544, 60)),
        (INF, 1.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10222594B2/embodiment-5")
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
    # From surface 31, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[30:-1])
    )
print(json.dumps(out))
