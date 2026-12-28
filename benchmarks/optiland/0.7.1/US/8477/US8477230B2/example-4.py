"""US8477230B2/example-4: zoom lens, 7 elements, 6.3 to 30.56 mm, f/2.45 to 6.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4

POSITIONS = {  # focal length, F-number, d3, d9, d11
    1: (6.3, 2.45, 15.21, 2.08, 3.08),
    2: (9.13, 2.99, 9.69, 4.83, 2.73),
    3: (13.67, 3.84, 5.66, 8.83, 2.13),
    4: (20.41, 5.02, 2.57, 13.78, 1.84),
    5: (30.56, 6.73, 0.3, 20.87, 1.8),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-2.647, 2.97954e-04, -1.7152e-06, 0.0),
    3: (0.0, 2.90137e-04, 1.96918e-06, 0.0),
    5: (-1.432, 4.58888e-04, 3.5286e-05, -2.75236e-06),
    6: (0.0, 2.27579e-03, -9.27755e-05, 7.10848e-07),
    9: (-0.7, -1.46636e-03, 2.65673e-04, 2.19727e-05),
    11: (-0.64, 1.08288e-03, -2.89123e-05, 4.34085e-07),
}  # fmt: skip


def rows(d3, d9, d11):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-10.845, 0.7, (1.52542, 55.78)),  # 1
        (11.22, 0.71, (1.63494, 23.22)),
        (40.344, d3, None),
        (INF, -0.2, None),  # 4: stop
        (5.421, 1.76, (1.7432, 49.34)),  # 5
        (-10.915, 0.1, None),
        (15.57, 1.0, (1.92286, 18.9)),
        (5.537, 1.5, (1.6935, 53.21)),
        (3.145, d9, None),
        (-48.975, 2.21, (1.52542, 55.78)),  # 10
        (-6.107, d11, None),
        (-10.0, 0.6, (1.52542, 55.78)),
        (-10.0, 0.3, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),  # 15
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8477230B2/example-4")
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
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
print(json.dumps(out))
