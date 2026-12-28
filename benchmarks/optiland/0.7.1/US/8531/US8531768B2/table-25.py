"""US8531768B2/table-25: zoom lens, 9 elements, 16.22 to 53.51 mm, f/2.9 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18, d20
    1: (16.22, 2.9, 47.1, 23.448, 7.235, 6.5, 3.186848),
    2: (29.34, 4.1, 25.9, 9.93, 21.86, 4.746, 3.196551),
    3: (53.51, 5.7, 15.0, 2.514, 45.775, 1.0, 3.208835),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.206e-04, 3.393e-07, -7.784e-10),
    4: (0.0, -1.4e-04, 4.05e-07, -1.029e-09),
    8: (-1.042, 2.58e-06, 1.078e-07, 0.0),
    9: (0.0, 6.311e-05, -9.766e-08, 0.0),
    17: (0.0, -2.043e-06, 3.878e-08, -1.706e-10),
    18: (0.0, 1.416e-05, 1.754e-08, -1.572e-10),
}  # fmt: skip


def rows(d6, d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (500.0, 1.2, (1.8042, 46.5)),  # 1
        (15.945, 5.228, None),
        (42.36, 1.4, (1.54358, 55.7)),
        (27.963, 0.105, None),
        (30.983, 2.617, (1.84666, 23.8)),  # 5
        (98.717, d6, None),
        (INF, 0.2, None),  # 7: stop
        (13.791, 3.542, (1.6935, 53.2)),
        (-36.511, 0.1, None),
        (27.027, 3.18, (1.618, 63.4)),  # 10
        (-29.985, 1.2, (1.6727, 32.2)),
        (10.191, 1.994, None),
        (-37.815, 1.477, (1.72916, 54.7)),
        (-16.106, 2.299, None),
        (-503.778, 0.8, (1.7725, 49.6)),  # 15
        (24.493, d16, None),
        (335.379, 5.187, (1.54358, 55.7)),
        (-28.721, d18, None),
        (INF, 2.0, (1.5168, 64.2)),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8531768B2/table-25")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
