"""US7492526B2/example-1: zoom lens, 11 elements, 6.455 to 73 mm, f/2.8 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d20, d22, d26
    1: (6.45456, 2.8, 1.2377, 21.35445, 4.86402, 4.00252, 2.865),
    2: (35, None, 27.99786, 5.3778, 9.52979, 7.21263, 2.865),
    3: (73, 4.7, 32.49665, 0.67747, 22.67821, 2.29346, 2.865),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8
    7: (-0.2695, 0.0, 2.6371e-07, -2.768e-08),
    13: (-1.4844, 0.0, 2.0123e-07, 0.0),
}


def rows(d5, d11, d20, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (136.9448, 1.3, (1.90366, 31.31)),  # 1
        (42.155, 4.3, (1.49782, 82.56)),
        (-97.0325, 0.1, None),
        (34.4091, 3.4, (1.74809, 52.3)),
        (150.4259, d5, None),  # 5
        (-171.0778, 1.0, (1.85049, 40.19)),
        (6.4551, 2.7, None),
        (-16.1874, 1.0, (1.816, 46.63)),
        (89.2268, 0.2, None),
        (18.8489, 2.0, (1.84666, 23.82)),  # 10
        (-30.5859, d11, None),
        (INF, 0.5, None),  # 12: stop
        (14.6189, 2.0, (1.58313, 59.56)),
        (-54.6567, 0.1, None),
        (6.8556, 2.4, (1.49782, 82.56)),  # 15
        (178.8279, 1.5, None),
        (-42.7757, 1.0, (1.90366, 31.31)),
        (6.8594, 1.0, None),
        (61.701, 1.5, (1.58313, 59.38)),
        (-11.8214, d20, None),  # 20
        (12.7868, 1.7, (1.49782, 82.56)),
        (54.329, d22, None),
        (INF, 1.65, (1.51633, 64.14)),
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7492526B2/example-1")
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


# Where the F-number is not given, 4 is used. No result depends on it.
out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / (f_number or 4))
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
