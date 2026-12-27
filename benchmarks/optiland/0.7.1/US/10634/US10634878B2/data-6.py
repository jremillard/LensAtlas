"""US10634878B2/data-6: zoom lens, 11 elements, 15.42 to 58 mm, f/2.06 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d10, d16, d18, d20, d22
    1: (15.42, 2.06, 0.88, 19.4, 4.01, 2.97, 1.99, 9.7, 7.44),
    2: (29.84, 3.0, 10.16, 9.56, 1.52, 4.92, 2.83, 19.24, 5.22),
    3: (58.0, 5.0, 18.49, 2.29, 0.49, 6.97, 3.46, 34.35, 1.43),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -1.84971e-05, 1.59907e-07, -2.77982e-10),
    7: (0.0, -1.34131e-05, 2.02566e-07, -1.82008e-10),
    11: (0.0, -2.7835e-05, -2.68313e-09, 2.42548e-10),
    12: (0.0, 2.05164e-05, 8.89926e-08, 0.0),
    20: (0.0, 1.54792e-05, -1.00363e-07, 4.84189e-10),
    21: (0.0, -2.50661e-05, 3.14979e-08, 0.0),
    22: (0.0, 2.92133e-05, -5.12449e-08, 2.44928e-10),
}  # fmt: skip


def rows(d3, d9, d10, d16, d18, d20, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (42.404, 1.4, (1.92286, 18.9)),  # 1
        (33.168, 4.14, (1.804, 46.6)),
        (125.784, d3, None),
        (180.373, 0.85, (1.883, 40.8)),
        (15.819, 6.0, None),  # 5
        (-106.231, 1.0, (1.59349, 67)),
        (29.694, 0.3, None),
        (22.099, 2.32, (1.95906, 17.5)),
        (41.78, d9, None),
        (INF, d10, None),  # 10: stop
        (15.387, 4.57, (1.804, 46.6)),
        (-99.467, 0.2, None),
        (21.029, 3.11, (1.883, 40.8)),
        (-65.437, 0.63, (2.00069, 25.5)),
        (11.045, 3.0, None),  # 15
        (INF, d16, None),
        (62.396, 2.64, (1.804, 46.6)),
        (-20.4, d18, None),
        (-22.524, 0.7, (1.58144, 40.8)),
        (82.582, d20, None),  # 20
        (-63.845, 3.6, (1.5316, 55.8)),
        (-19.406, d22, None),
        (INF, 1.33, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10634878B2/data-6")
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
