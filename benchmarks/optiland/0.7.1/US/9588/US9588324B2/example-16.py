"""US9588324B2/example-16: zoom lens, 13 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d3, d8, d10, d19, d23
    1: (12.4, 1.8, 45.89, 0.5, 5.13, 10.6, 1.21, 10.0),
    2: (21.04, 2.2, None, 8.88, 3.68, 5.1, 1.04, 16.56),
    3: (35.71, 2.42, None, 16.4, 3.5, 0.85, 0.5, 26.36),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 1.12228e-05, -3.01217e-09, -4.98725e-11),
    5: (0.0, -1.11534e-05, 8.30052e-08, 0.0),
    9: (0.0, 1.95366e-05, 1.35081e-07, 0.0),
    12: (0.0, -1.14615e-05, 1.46739e-08, 3.41441e-11),
    13: (0.0, 3.51478e-05, -4.11266e-08, 0.0),
    19: (0.0, 1.26189e-04, -1.5792e-07, 3.27032e-09),
    22: (0.0, -7.20692e-05, -8.40782e-08, 0.0),
    23: (0.0, -1.02605e-04, 2.38304e-07, 0.0),
}  # fmt: skip


def rows(d3, d8, d10, d19, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (39.968, 1.2, (1.92286, 20.88)),  # 1
        (31.467, 6.29, (1.72916, 54.68)),
        (214.592, d3, None),
        (193.367, 0.7, (1.85135, 40.1)),
        (11.616, 6.91, None),  # 5
        (-58.037, 0.7, (1.83481, 42.71)),
        (52.279, 3.46, (1.94595, 17.98)),
        (-40.732, d8, None),
        (-16.0, 0.7, (1.85135, 40.1)),
        (-33.17, d10, None),  # 10
        (INF, 1.2, None),  # 11: stop
        (17.935, 6.55, (1.7432, 49.34)),
        (-42.043, 2.39, None),
        (37.515, 5.57, (1.58313, 59.38)),
        (-15.643, 0.7, (1.92286, 20.88)),  # 15
        (210.16, 0.68, None),
        (-2190.331, 0.7, (1.85135, 40.1)),
        (31.667, 5.98, (1.58313, 59.38)),
        (-16.363, d19, None),
        (-28.878, 3.95, (1.94595, 17.98)),  # 20
        (-18.301, 1.92, None),
        (-19.306, 0.8, (1.85135, 40.1)),
        (-89.476, d23, None),
        (INF, 4.0, (1.51633, 64.14)),
        (INF, 1.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9588324B2/example-16")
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
