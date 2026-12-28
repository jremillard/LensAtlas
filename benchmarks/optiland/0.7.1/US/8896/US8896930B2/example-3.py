"""US8896930B2/example-3: zoom lens, 11 elements, 4 to 63.66 mm, f/1.85 to 3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d14, d17
    1: (4.0, 1.85, 29.34, 0.7, 25.62, 5.82, 1.59),
    2: (37.98, 2.9, 3.39, 21.93, 4.39, 2.74, 4.66),
    3: (63.66, 3.3, 2.02, 24.82, 1.5, 5.91, 1.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.61404, -1.86633e-05, 2.55237e-06, -6.23835e-08, 1.26776e-09),
    14: (0.0, 5.10805e-05, 1.63442e-06, 0.0, 0.0),
    18: (0.0, -3.14074e-06, 4.19374e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d14, d17):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (52.181, 1.0, (1.84666, 23.9)),  # 1
        (26.676, 4.7, (1.60311, 60.6)),
        (-544.079, 0.18, None),
        (24.92, 3.12, (1.72916, 54.7)),
        (68.982, d5, None),  # 5
        (62.312, 0.65, (1.883, 40.8)),
        (5.847, 2.56, None),
        (-21.65, 0.6, (1.804, 46.6)),
        (17.646, 0.44, None),
        (12.073, 1.54, (1.92286, 18.9)),  # 10
        (73.728, d11, None),
        (INF, 1.3, None),  # 12: stop
        (18.602, 1.74, (1.6935, 53.2)),
        (-48.847, d14, None),
        (12.623, 0.6, (1.80518, 25.4)),  # 15
        (6.184, 3.02, (1.60311, 60.6)),
        (-22.932, d17, None),
        (40.075, 0.8, (1.66998, 39.3)),
        (7.105, 3.03, None),
        (10.719, 1.86, (1.60311, 60.6)),  # 20
        (-57.581, 4.31, None),
        (INF, 2.4, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8896930B2/example-3")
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
