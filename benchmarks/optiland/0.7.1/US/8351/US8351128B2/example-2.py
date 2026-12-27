"""US8351128B2/example-2: zoom lens, 6 elements, 5.13 to 16.31 mm, f/2.88 to 5.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d11, d13
    1: (5.13, 2.88, 13.1, 4.21, 3.86),
    2: (12.58, 4.48, 3.21, 11.86, 3.85),
    3: (20.04, 6.07, 0.68, 19.5, 3.85),
    4: (8.86, 3.68, 6.08, 8.03, 3.85),
    5: (16.31, 5.27, 1.66, 15.68, 3.85),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-62.5496, -3.26308e-04, 1.21319e-05, -1.15617e-07, 2.90934e-10),
    2: (-2.98511, 1.55377e-03, -1.45275e-05, 4.52972e-07, 1.66565e-08),
    6: (-0.899768, 1.19555e-03, 1.35242e-05, 4.22012e-06, -1.90053e-07),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (18.824, 1.0, (1.84954, 40.1)),  # 1
        (4.576, 1.67, None),
        (7.068, 2.0, (1.92286, 18.9)),
        (10.17, d4, None),
        (INF, -0.3, None),  # 5: stop
        (4.01, 1.7, (1.84954, 40.1)),
        (14.951, 0.5, (1.80809, 22.8)),
        (3.353, 0.68, None),
        (9.515, 1.0, (1.7725, 49.6)),
        (-28.74, 0.1, None),  # 10
        (INF, d11, None),
        (35.056, 1.3, (1.60311, 60.6)),
        (-26.345, d13, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 0.5, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8351128B2/example-2")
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
