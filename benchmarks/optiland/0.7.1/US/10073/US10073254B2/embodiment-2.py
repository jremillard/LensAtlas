"""US10073254B2/embodiment-2: zoom lens, 15 elements, 4.43 to 6.32 mm, f/3.39 to 3.78. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, d7, d13, d23, d26, d29
    1: (4.43, 3.39, 0.46, 26.09, 1.85, 2.22, 7.32),
    2: (10.02, 4.38, 6.64, 13.24, 2.31, 3.97, 13.43),
    3: (170.0, 7.1, 31.71, 0.98, 5.96, 20.7, 2.74),
    4: (69.97, 5.64, 28.22, 2.91, 5.99, 5.18, 17.88),
    5: (6.32, 3.78, 2.11, 18.88, 2.15, 2.53, 9.73),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.53626, -4.20954e-04, -1.15764e-05, 3.04832e-07),
    16: (0.0, -7.50382e-05, -8.35378e-07, 7.0062e-07),
    22: (0.0, 1.09347e-04, -1.66941e-05, 0.0),
    27: (-0.788281, -1.85108e-05, 8.76221e-08, 0.0),
}  # fmt: skip


def rows(d7, d13, d23, d26, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (54.984, 0.9, (1.91082, 35.3)),  # 1
        (27.552, 3.6, (1.497, 81.5)),
        (226.851, 0.05, None),
        (31.74, 2.45, (1.497, 81.5)),
        (94.559, 0.05, None),  # 5
        (36.744, 2.3, (1.59282, 68.6)),
        (193.807, d7, None),
        (375.862, 0.45, (1.83481, 42.7)),
        (5.904, 3.39, None),
        (-19.024, 0.35, (1.804, 46.6)),  # 10
        (19.024, 0.05, None),
        (12.082, 1.68, (1.92286, 18.9)),
        (162.609, d13, None),
        (INF, -0.6, None),
        (6.985, 1.97, (1.4971, 81.6)),  # 15
        (69.69, 1.34, None),
        (INF, 0.76, None),  # 17: stop
        (8.627, 1.0, (1.48749, 70.2)),
        (10.053, 0.3, (1.91082, 35.3)),
        (5.371, 0.35, None),  # 20
        (7.177, 2.0, (1.4971, 81.6)),
        (-35.927, 0.1, None),
        (INF, d23, None),
        (-16.323, 0.4, (1.48749, 70.2)),
        (6.759, 0.95, (1.51742, 52.4)),  # 25
        (21.069, d26, None),
        (14.928, 3.6, (1.55332, 71.7)),
        (-15.143, 0.5, (1.95906, 17.5)),
        (-20.347, d29, None),
        (INF, 1.0, (1.51633, 64.1)),  # 30
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10073254B2/embodiment-2")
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
print(json.dumps(out))
