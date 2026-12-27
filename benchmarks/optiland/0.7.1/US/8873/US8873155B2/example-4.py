"""US8873155B2/example-4: zoom lens, 11 elements, 6 to 24 mm, f/1.53 to 2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d17, d20
    1: (6.0, 1.53, 38.33, 0.3, 17.96, 3.05, 3.51, 5.0),
    2: (12.1, 2.0, None, 5.64, 6.58, 1.18, 4.82, 7.71),
    3: (24.0, 2.28, None, 14.48, 1.9, 1.43, 10.82, 6.88),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.678386, -1.00803e-04, -2.30352e-06, 6.98164e-08, -2.44475e-09, 2.26698e-11),
    12: (0.0, 6.50217e-05, 9.59061e-07, 2.19062e-08, -2.68783e-10, 0.0),
    13: (0.0, -3.18719e-04, -1.08089e-06, 3.22456e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d17, d20):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (25.13, 1.0, (1.95906, 17.5)),  # 1
        (19.602, 5.1, (1.816, 46.6)),
        (79.701, d3, None),
        (38.809, 0.8, (1.95874, 32.3)),
        (8.91, 5.16, None),  # 5
        (-41.275, 0.6, (1.6516, 58.5)),
        (16.248, 1.35, None),
        (17.094, 1.96, (1.95906, 17.5)),
        (51.725, d9, None),
        (INF, d10, None),  # 10: stop
        (10.012, 3.64, (1.8208, 42.7)),
        (-35.342, 0.2, None),
        (21.915, 2.19, (1.59522, 67.7)),
        (-23.835, 0.6, (1.84666, 23.9)),
        (8.669, 2.14, None),  # 15
        (-11.751, 1.42, (1.497, 81.5)),
        (-7.718, d17, None),
        (15.011, 2.63, (1.91082, 35.3)),
        (-89.579, 0.6, (1.95906, 17.5)),
        (39.342, d20, None),  # 20
        (INF, 1.1, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8873155B2/example-4")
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
