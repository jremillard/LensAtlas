"""US10634878B2/data-1: zoom lens, 9 elements, 15.45 to 43.7 mm, f/2.88 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d7, d13, d17, d19
    1: (15.45, 2.88, 20.75, 1.87, 5.35, 5.42, 7.93),
    2: (26.05, 4.0, 7.77, 1.94, 6.98, 15.57, 6.39),
    3: (43.7, 5.77, 2.12, 0.1, 10.31, 31.32, 3.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.29993e-05, -2.10057e-07, 1.0597e-09, 0.0),
    4: (0.0, -3.26997e-05, -2.89658e-07, 1.75014e-09, -2.31976e-12),
    8: (0.0, -6.50277e-05, -5.56369e-07, -4.17807e-09, 0.0),
    9: (0.0, 2.15406e-05, -2.86214e-07, 0.0, 0.0),
    15: (0.0, 2.53751e-06, -4.54443e-08, -1.37807e-10, 0.0),
    18: (0.0, -2.39006e-05, 1.71586e-08, 0.0, 0.0),
    19: (0.0, 3.74727e-05, -1.29539e-07, 3.60781e-10, 0.0),
}  # fmt: skip


def rows(d6, d7, d13, d17, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (72.385, 0.85, (1.95375, 32.3)),  # 1
        (15.467, 4.37, None),
        (69.59, 1.4, (1.58254, 59.4)),
        (30.598, 0.15, None),
        (22.015, 2.13, (1.95906, 17.5)),  # 5
        (43.965, d6, None),
        (INF, d7, None),  # 7: stop
        (13.218, 2.67, (1.6935, 53.2)),
        (-451.693, 0.85, None),
        (19.036, 2.88, (2.001, 29.1)),  # 10
        (-13.619, 0.6, (1.85478, 24.8)),
        (8.657, 2.0, None),
        (INF, d13, None),
        (432.415, 2.05, (1.76802, 49.2)),
        (-25.201, 2.65, None),  # 15
        (-24.719, 0.7, (1.8061, 33.3)),
        (-79.764, d17, None),
        (-71.0, 3.6, (1.5316, 55.8)),
        (-19.774, d19, None),
        (INF, 1.33, (1.51633, 64.1)),  # 20
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10634878B2/data-1")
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
