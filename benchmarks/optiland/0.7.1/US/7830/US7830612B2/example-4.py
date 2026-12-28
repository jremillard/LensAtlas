"""US7830612B2/example-4: zoom lens, 13 elements, 6 to 99.98 mm, f/2.9 to 4.36. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21, d24
    1: (6.0, 2.9, 30.77, 0.7, 19.83, 1.5, 9.15, 8.19),
    2: (24.02, 3.29, 8.46, 23.55, 3.89, 3.94, 7.92, 15.12),
    3: (99.98, 4.36, 2.05, 38.58, 1.47, 4.18, 20.8, 5.32),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-1.19364, 2.35674e-05, -7.558e-07, 8.6582e-08),
    14: (-1554.14, -3.64989e-05, 3.74564e-06, 2.59198e-08),
}  # fmt: skip


def rows(d5, d11, d18, d21, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (70.878, 1.3, (1.8061, 33.3)),  # 1
        (32.968, 4.7, (1.497, 81.5)),
        (-111.35, 0.1, None),
        (26.866, 2.4, (1.60311, 60.6)),
        (54.549, d5, None),  # 5
        (26.963, 0.7, (1.883, 40.8)),
        (6.026, 2.6, None),
        (-20.552, 0.6, (1.6968, 55.5)),
        (23.424, 0.4, None),
        (12.212, 1.7, (1.92286, 18.9)),  # 10
        (39.217, d11, None),
        (INF, 1.5, None),  # 12: stop
        (15.113, 2.0, (1.6935, 53.2)),
        (-110.436, 3.0, None),
        (45.026, 0.6, (1.84666, 23.9)),  # 15
        (11.428, 0.27, None),
        (11.905, 2.0, (1.60311, 60.6)),
        (-19.292, d18, None),
        (25.973, 1.2, (1.76182, 26.5)),
        (30.131, 0.6, (1.60311, 60.6)),  # 20
        (9.597, d21, None),
        (18.697, 3.2, (1.804, 46.6)),
        (-13.236, 0.6, (1.80518, 25.4)),
        (-61.067, d24, None),
        (INF, 0.5, (1.51633, 64.1)),  # 25
        (INF, 0.45, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7830612B2/example-4")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
