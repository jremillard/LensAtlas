"""US10908400B2/example-13: zoom lens, 9 elements, 2.36 to 14.14 mm, f/1.44 to 2.56. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d17
    1: (2.36, 1.44, 37.1, 0.82, 12.92, 5.48, 1.72),
    2: (8.45, 2.0, None, 11.1, 3.02, 3.46, 3.74),
    3: (14.14, 2.56, None, 12.47, 1.0, 1.45, 5.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -7.98794e-04, -1.88755e-05, 1.06394e-06, -1.28564e-07, 2.7667e-09),
    12: (0.0, 6.97932e-04, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (18.53, 3.33, (1.7725, 49.6)),  # 1
        (-287.38, 0.7, (1.95906, 17.5)),
        (91.28, d3, None),
        (23.352, 0.4, (2.0509, 26.9)),
        (4.468, 2.83, None),  # 5
        (-9.213, 0.35, (1.83481, 42.7)),
        (88.329, 0.33, None),
        (19.511, 1.29, (1.98738, 16.4)),
        (-26.019, d9, None),
        (INF, d10, None),  # 10: stop
        (4.945, 2.5, (1.55332, 71.7)),
        (-13.459, 0.15, None),
        (4.228, 2.12, (1.497, 81.5)),
        (49.391, 0.35, (2.001, 29.1)),
        (2.99, 0.62, None),  # 15
        (5.476, 1.4, (1.497, 81.5)),
        (-12.319, d17, None),
        (INF, 1.1, (1.51633, 64.1)),
        (INF, 1.22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10908400B2/example-13")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
