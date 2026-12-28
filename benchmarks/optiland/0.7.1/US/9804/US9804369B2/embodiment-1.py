"""US9804369B2/embodiment-1: zoom lens, 12 elements, 4.82 to 120.36 mm, f/1.65 to 4. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d20, d23
    1: (4.82, 1.65, 33.97, 0.6, 27.32, 11.23, 7.79),
    2: (41.91, 3.58, 4.43, 21.88, 6.04, 3.8, 15.22),
    3: (120.36, 4.0, 1.55, 26.55, 1.37, 16.97, 2.05),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7
    17: (-1.02686, -1.84598e-05, 0.0, 2.58119e-06, 0.0, 1.1754e-08),
    18: (-12.1069, -3.21956e-05, 0.0, 4.618e-06, 0.0, -1.59425e-08),
}  # fmt: skip


def rows(d7, d15, d20, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (55.0, 1.25, (1.85478, 24.8)),  # 1
        (32.797, 5.73, (1.497, 81.5)),
        (279.125, 0.15, None),
        (34.086, 3.95, (1.497, 81.5)),
        (134.865, 0.1, None),  # 5
        (30.111, 2.67, (1.6968, 55.5)),
        (63.538, d7, None),
        (54.884, 0.5, (1.95375, 32.3)),
        (6.097, 2.16, None),
        (30.843, 0.45, (1.83481, 42.7)),  # 10
        (16.287, 1.52, None),
        (-16.393, 0.45, (1.83481, 42.7)),
        (33.793, 0.15, None),
        (16.874, 1.72, (1.95906, 17.5)),
        (-48.857, d15, None),  # 15
        (INF, 1.0, None),  # 16: stop
        (10.691, 4.72, (1.58313, 59.5)),
        (-24.394, 1.46, None),
        (21.604, 0.5, (2.00069, 25.5)),
        (10.45, d20, None),  # 20
        (18.509, 3.9, (1.60311, 60.6)),
        (-10.164, 0.5, (2.00069, 25.5)),
        (-17.092, d23, None),
        (INF, 1.5, (1.515, 70)),
        (INF, 3.8, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9804369B2/embodiment-1")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
