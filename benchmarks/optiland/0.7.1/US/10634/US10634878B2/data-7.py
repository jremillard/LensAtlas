"""US10634878B2/data-7: zoom lens, 11 elements, 15.45 to 58 mm, f/2.06 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d10, d20, d22
    1: (15.45, 2.06, 0.66, 22.45, 2.64, 4.77, 8.97),
    2: (30.2, 4.0, 4.44, 8.7, 1.92, 19.98, 6.17),
    3: (58.0, 5.0, 15.98, 2.23, 0.71, 36.28, 3.27),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 4.73869e-05, -3.44001e-07, 1.43598e-09),
    7: (0.0, 6.44763e-05, -4.29196e-07, 2.01664e-09),
    11: (0.0, -2.75727e-05, 1.79127e-08, 8.02041e-10),
    12: (0.0, 2.28715e-05, 1.78087e-07, 0.0),
    19: (0.0, -3.83374e-05, 1.12279e-06, 0.0),
    20: (0.0, -3.87533e-05, 1.07352e-06, -1.07522e-09),
    22: (0.0, 3.98755e-05, 2.43085e-08, -2.22202e-10),
}  # fmt: skip


def rows(d3, d9, d10, d20, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (59.419, 1.4, (1.92286, 18.9)),  # 1
        (41.939, 3.73, (1.804, 46.6)),
        (403.193, d3, None),
        (604.628, 0.85, (1.883, 40.8)),
        (17.462, 6.0, None),  # 5
        (-55.628, 1.0, (1.59349, 67)),
        (64.027, 0.3, None),
        (22.083, 2.28, (1.95906, 17.5)),
        (40.471, d9, None),
        (INF, d10, None),  # 10: stop
        (15.881, 4.78, (1.804, 46.6)),
        (-102.333, 0.2, None),
        (22.194, 2.83, (1.883, 40.8)),
        (-73.664, 0.69, (2.00069, 25.5)),
        (11.648, 3.0, None),  # 15
        (INF, 4.0, None),
        (214.709, 2.43, (1.804, 46.6)),
        (-18.869, 4.08, None),
        (-22.518, 0.7, (1.57501, 41.5)),
        (74.572, d20, None),  # 20
        (-132.983, 3.6, (1.5316, 55.8)),
        (-23.101, d22, None),
        (INF, 1.33, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10634878B2/data-7")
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
print(json.dumps(out))
