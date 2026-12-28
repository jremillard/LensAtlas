"""US8964304B2/example-1: zoom lens, 7 elements, 5.13 to 49.41 mm, f/3.56 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d3, d7, d12, d14
    1: (5.13, 3.56, 1.33, 20.52, 6.32, 4.29),
    2: (8.56, 4.05, 4.29, 11.42, 6.5, 6.56),
    3: (21.78, 4.96, 15.78, 3.63, 7.37, 10.38),
    4: (49.41, 5.77, 25.75, 0.4, 15.33, 6.78),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    4: (0.0, 0.0, 0.0, 0.0, 1.06383e-06, 0.0, -1.4593e-08, 0.0, 7.14729e-11, 0.0, 0.0),
    5: (-0.495506, -1.76485e-04, 1.72153e-04, -7.91343e-05, 1.1994e-05, 0.0, 7.82138e-08, 0.0, -1.05403e-08, 0.0, 1.66656e-10),
    8: (-0.980727, 0.0, 1.86868e-06, 0.0, -1.03744e-05, 0.0, -4.85111e-07, 0.0, -1.92301e-06, 0.0, 0.0),
    9: (0.0, 0.0, -2.94322e-04, 0.0, 4.63543e-05, 0.0, -2.12448e-05, 0.0, 0.0, 0.0, 0.0),
    13: (-2.81797, -2.20563e-04, -9.02156e-05, 0.0, 2.4607e-08, 0.0, -2.68077e-08, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 0.0, -2.27433e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d12, d14):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (26.848, 0.7, (2.00069, 25.5)),  # 1
        (16.823, 3.04, (1.804, 46.6)),
        (169.01, d3, None),
        (-45.145, 0.7, (1.864, 40.6)),
        (5.6, 1.52, None),  # 5
        (8.492, 1.6, (1.95906, 17.5)),
        (15.319, d7, None),
        (4.758, 1.28, (1.58313, 59.4)),
        (-34.905, 0.4, None),
        (5.297, 0.68, (1.94595, 18)),  # 10
        (3.479, 0.7, None),
        (INF, d12, None),  # 12: stop
        (16.046, 1.26, (1.6935, 53.2)),
        (393.282, d14, None),
        (INF, 0.8, (1.51633, 64.1)),  # 15
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8964304B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
print(json.dumps(out))
