"""US7688520B2/example-1: zoom lens, 11 elements, 6.22 to 29.89 mm, f/2.88 to 4.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d3, d11, d20, d22
    1: (6.22, 2.88, 0.3, 17.49, 4.77, 5.58),
    2: (13.52, 3.49, 8.78, 6.04, 5.49, 10.26),
    3: (29.89, 4.57, 20.58, 2.08, 16.35, 8.99),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8
    13: (1.43178, -0.000201411, -1.69744e-06, 2.82246e-08),
    14: (-0.618021, 0.000113642, -6.7066e-07, 5.94851e-08),
}  # fmt: skip


def rows(d3, d11, d20, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (27.364, 1.2, (1.84666, 23.9)),  # 1
        (20.088, 4.0, (1.7725, 49.6)),
        (66.608, d3, None),
        (21.154, 0.95, (1.883, 40.8)),
        (7.854, 2.52, None),  # 5
        (17.211, 0.9, (1.883, 40.8)),
        (8.731, 3.14, None),
        (-24.403, 0.8, (1.804, 46.6)),
        (166.576, 0.2, None),
        (16.917, 1.8, (1.92286, 18.9)),  # 10
        (94.775, d11, None),
        (INF, 1.5, None),  # 12: stop
        (12.089, 2.2, (1.58313, 59.4)),
        (-21.698, 0.2, None),
        (6.003, 2.4, (1.48749, 70.2)),  # 15
        (13.648, 0.7, (2.00069, 25.5)),
        (5.537, 1.46, None),
        (-19.438, 1.2, (1.48749, 70.2)),
        (-10.131, 0.5, None),
        (INF, d20, None),  # 20
        (15.301, 2.0, (1.48749, 70.2)),
        (109.326, d22, None),
        (INF, 1.1, (1.51633, 64.1)),
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7688520B2/example-1")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
