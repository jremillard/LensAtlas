"""US10126523B2/embodiment-2: zoom lens, 10 elements, 4.09 to 19.51 mm, f/3.6 to 5.78. Optiland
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

POSITIONS = {  # focal length, F-number, d6, d11, d14, d18, d22
    1: (4.09, 3.6, 0.1, 3.94, 4.5, 2.96, 1.98),
    2: (9.22, 4.84, 2.23, 1.82, 2.2, 2.35, 4.88),
    3: (19.51, 5.78, 4.36, 0.1, 0.1, 1.17, 7.75),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -4.08282e-04, -4.13059e-07, 0.0),
    6: (0.0, 6.27962e-04, -1.67401e-06, 0.0),
    7: (0.0, -7.69901e-05, 0.0, 0.0),
    8: (0.0, -7.8291e-04, 0.0, 0.0),
    12: (0.0, -2.41136e-03, -8.84533e-05, 0.0),
    15: (0.0, -2.14344e-03, 2.10727e-06, 0.0),
    22: (0.0, 3.07832e-03, 1.08571e-04, 2.18915e-05),
}  # fmt: skip


def rows(d6, d11, d14, d18, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (-149.866, 0.3, (2.00069, 25.5)),  # 1
        (17.285, 0.58, None),
        (INF, 6.2, (2.001, 29.1)),
        (INF, 0.1, None),
        (6.688, 1.52, (1.59201, 67)),  # 5
        (-10.425, d6, None),
        (-28.489, 0.3, (1.80139, 45.5)),
        (5.027, 0.54, None),
        (-9.631, 0.3, (1.8061, 40.9)),
        (5.38, 0.82, (1.95906, 17.5)),  # 10
        (31.667, d11, None),
        (4.242, 0.8, (1.4971, 81.6)),
        (25.217, 0.13, None),
        (INF, d14, None),  # 14: stop
        (9.096, 2.1, (1.61881, 63.9)),  # 15
        (-3.921, 0.1, None),
        (-3.72, 0.3, (1.95906, 17.5)),
        (-5.037, d18, None),
        (-43.062, 1.3, (1.80809, 22.8)),
        (-5.633, 0.1, None),  # 20
        (-7.406, 0.3, (1.9027, 31)),
        (6.553, d22, None),
        (INF, 0.25, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10126523B2/embodiment-2")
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
