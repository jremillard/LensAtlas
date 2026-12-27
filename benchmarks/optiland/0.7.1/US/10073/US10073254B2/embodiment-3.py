"""US10073254B2/embodiment-3: zoom lens, 13 elements, 4.43 to 6.68 mm, f/3.15 to 3.5. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d11, d20, d23, d27
    1: (4.43, 3.15, 0.96, 23.96, 1.85, 1.87, 8.58),
    2: (12.23, 4.15, 9.62, 9.83, 1.55, 3.84, 16.99),
    3: (167.3, 7.1, 33.46, 0.98, 8.65, 25.82, 4.8),
    4: (78.77, 5.16, 30.96, 2.09, 8.3, 11.81, 18.17),
    5: (6.68, 3.5, 3.36, 16.36, 1.78, 2.48, 11.6),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.0142527, -2.67758e-05, -5.2128e-06, -5.49474e-07),
    14: (0.0, 4.38468e-04, -2.46625e-05, -2.30508e-07),
    18: (-1.8104, 1.22671e-03, -1.87544e-05, 8.55101e-08),
    19: (0.0, 9.61999e-04, 6.46407e-06, 0.0),
    24: (-3.95679, 4.74186e-05, -3.29907e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d20, d23, d27):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (54.22, 0.9, (1.91082, 35.3)),  # 1
        (26.809, 4.2, (1.497, 81.5)),
        (-561.206, 0.05, None),
        (27.232, 3.3, (1.59282, 68.6)),
        (249.179, d5, None),  # 5
        (-567.803, 0.45, (1.83481, 42.7)),
        (6.047, 3.41, None),
        (-19.44, 0.35, (1.7725, 49.6)),
        (19.44, 0.05, None),
        (12.13, 1.65, (1.92286, 18.9)),  # 10
        (94.339, d11, None),
        (INF, -0.6, None),
        (7.314, 2.03, (1.4971, 81.6)),
        (57.908, 1.34, None),
        (INF, 0.76, None),  # 15: stop
        (9.256, 0.4, (2.00069, 25.5)),
        (6.764, 0.35, None),
        (11.989, 2.0, (1.4971, 81.6)),
        (-54.486, 0.1, None),
        (INF, d20, None),  # 20
        (-13.566, 0.4, (1.48749, 70.2)),
        (11.911, 1.5, (1.51742, 52.4)),
        (-48.873, d23, None),
        (18.985, 3.5, (1.5316, 55.8)),
        (-12.965, 0.05, None),  # 25
        (-13.794, 0.5, (1.95906, 17.5)),
        (-21.357, d27, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10073254B2/embodiment-3")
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
print(json.dumps(out))
