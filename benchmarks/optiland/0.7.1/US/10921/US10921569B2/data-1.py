"""US10921569B2/data-1: zoom lens, 13 elements, 9.06 to 30.07 mm, f/1.65 to 2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d3, d11, d17, d19, d21, d25
    1: (9.06, 1.65, 0.4, 12.66, 10.2, 3.87, 2.68, 5.12),
    2: (16.51, 2.3, 5.93, 5.13, 8.64, 5.64, 4.08, 9.43),
    3: (30.07, 2.47, 13.02, 0.6, 7.51, 6.78, 8.41, 11.83),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 2.32688e-06, 9.59835e-08, 3.12157e-09),
    13: (0.0, -2.90991e-05, 5.05408e-08, 0.0),
    14: (0.0, 3.07821e-05, -4.676e-09, 0.0),
    21: (0.0, 3.0486e-05, 2.12116e-07, -3.73039e-10),
    24: (0.0, -5.65313e-05, 7.35204e-08, -1.14484e-09),
}  # fmt: skip


def rows(d3, d11, d17, d19, d21, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (39.372, 0.9, (1.98738, 16.4)),  # 1
        (25.087, 4.05, (1.883, 40.8)),
        (489.577, d3, None),
        (50.816, 0.75, (1.85135, 40.1)),
        (9.801, 4.05, None),  # 5
        (-21.209, 0.55, (1.883, 40.8)),
        (65.35, 0.05, None),
        (29.204, 1.95, (2.00272, 19.3)),
        (-30.432, 0.7, None),
        (-14.786, 0.5, (1.804, 46.6)),  # 10
        (-170.404, d11, None),
        (INF, 0.25, None),  # 12: stop
        (19.204, 3.0, (1.76802, 49.2)),
        (-34.229, 0.05, None),
        (15.697, 2.45, (1.7725, 49.6)),  # 15
        (-802.587, 0.5, (1.85478, 24.8)),
        (11.886, d17, None),
        (21.899, 2.35, (1.59282, 68.6)),
        (-63.849, d19, None),
        (77.84, 1.8, (1.55332, 71.7)),  # 20
        (-36.781, d21, None),
        (-53.199, 0.55, (1.89286, 20.4)),
        (54.967, 0.05, None),
        (14.199, 1.6, (1.76802, 49.2)),
        (21.261, d25, None),  # 25
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 0.88, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10921569B2/data-1")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
print(json.dumps(out))
