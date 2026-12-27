"""US9599800B2/embodiment-4: zoom lens, 11 elements, 4.37 to 88 mm, f/3.6 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d18, d22
    1: (4.37, 3.6, 0.16, 16.76, 6.34, 2.23),
    2: (10.56, 4.69, 8.62, 7.13, 7.37, 7.36),
    3: (88.0, 7.1, 38.9, 1.95, 21.35, 2.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-15323.5, -1.06261e-04, 2.70933e-05, -4.21559e-07, 2.04092e-10),
    7: (0.0933274, -5.23477e-04, 1.11719e-04, -6.50643e-06, 3.57126e-07),
    13: (1.23797, -1.31907e-03, 1.66317e-05, -7.61898e-06, -5.41705e-07),
    14: (13.6548, 4.52502e-04, 8.82187e-05, -1.29707e-05, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (41.603, 0.82, (2.001, 29.1)),  # 1
        (23.724, 4.67, (1.497, 81.5)),
        (106.832, 0.05, None),
        (25.602, 3.92, (1.65858, 43.2)),
        (99.892, d5, None),  # 5
        (157.224, 0.4, (1.85135, 40.1)),
        (5.803, 2.74, None),
        (-17.703, 0.3, (1.83481, 42.7)),
        (23.92, 0.17, None),
        (12.174, 1.4, (1.95906, 17.5)),  # 10
        (101.566, d11, None),
        (INF, -0.2, None),  # 12: stop
        (6.6, 1.6, (1.6935, 53.2)),
        (-14.514, 0.05, None),
        (5.075, 1.4, (1.51823, 58.9)),  # 15
        (29.801, 0.3, (2.001, 29.1)),
        (4.146, 1.0, None),
        (INF, d18, None),
        (10.887, 2.17, (1.5316, 55.8)),
        (-20.832, 0.05, None),  # 20
        (-23.885, 0.35, (1.92286, 18.9)),
        (-69.304, d22, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9599800B2/embodiment-4")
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
