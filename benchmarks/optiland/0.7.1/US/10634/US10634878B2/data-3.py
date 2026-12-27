"""US10634878B2/data-3: zoom lens, 9 elements, 15.46 to 44.06 mm, f/2.88 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d7, d17, d19
    1: (15.46, 2.88, 22.06, 2.0, 7.59, 8.08),
    2: (25.98, 4.0, 10.86, 0.31, 18.79, 6.48),
    3: (44.06, 5.77, 2.05, 0.95, 35.69, 5.08),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.8333e-05, -1.60396e-07, 1.25292e-09, 0.0),
    4: (0.0, -4.47779e-05, -3.18998e-07, 3.12463e-09, -7.99987e-12),
    8: (0.0, -5.35647e-05, -5.56536e-07, -6.46988e-09, 0.0),
    9: (0.0, 4.12119e-05, -4.95645e-07, 0.0, 0.0),
    15: (0.0, 3.55964e-05, 5.5956e-07, -8.33974e-10, 0.0),
    18: (0.0, -2.26492e-05, 1.83959e-08, 0.0, 0.0),
    19: (0.0, 4.5829e-05, -1.14816e-07, 4.13267e-10, 0.0),
}  # fmt: skip


def rows(d6, d7, d17, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (86.354, 0.85, (1.95375, 32.3)),  # 1
        (15.365, 4.4, None),
        (68.69, 1.4, (1.58254, 59.4)),
        (32.643, 0.15, None),
        (22.569, 2.11, (1.95906, 17.5)),  # 5
        (46.608, d6, None),
        (INF, d7, None),  # 7: stop
        (13.458, 2.6, (1.6935, 53.2)),
        (-268.733, 0.35, None),
        (23.54, 3.15, (2.001, 29.1)),  # 10
        (-12.32, 0.82, (1.85478, 24.8)),
        (10.262, 2.0, None),
        (INF, 3.71, None),
        (-53.517, 1.47, (1.76802, 49.2)),
        (-21.12, 2.65, None),  # 15
        (-31.732, 0.7, (1.8061, 33.3)),
        (-142.834, d17, None),
        (-50.467, 3.6, (1.5316, 55.8)),
        (-17.585, d19, None),
        (INF, 1.33, (1.51633, 64.1)),  # 20
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10634878B2/data-3")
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
print(json.dumps(out))
