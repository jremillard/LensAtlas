"""US8107171B2/embodiment-3: zoom lens, 12 elements, 5.99 to 84 mm, f/3.43 to 6.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d23
    1: (5.99, 3.43, 33.74, 1.0, 13.79, 1.9, 5.96, 5.06),
    2: (19.31, 4.58, 11.37, 10.7, 4.01, 1.71, 3.5, 15.95),
    3: (84.0, 6.09, 2.6, 23.32, 0.32, 3.07, 21.82, 6.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.10035, 6.44761e-04, 2.11764e-05, -6.91246e-07, 6.04302e-08),
    12: (-1.59948, 1.53111e-04, 1.87543e-05, 2.79099e-06, -8.81726e-08),
    13: (-128.089, -3.14007e-05, 2.72446e-05, 3.04532e-06, -1.02041e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (47.512, 0.9, (1.80518, 25.4)),  # 1
        (28.47, 2.5, (1.43875, 95)),
        (-103.246, 0.2, None),
        (24.516, 1.95, (1.60311, 60.6)),
        (105.244, d5, None),  # 5
        (-54.28, 0.9, (1.85135, 40.1)),
        (6.396, 1.55, None),
        (-15.15, 0.6, (1.804, 46.6)),
        (18.473, 0.2, None),
        (11.244, 1.3, (1.94595, 18)),  # 10
        (156.095, d11, None),
        (7.541, 1.4, (1.58313, 59.4)),
        (-40.115, 0.92, None),
        (INF, 1.48, None),  # 14: stop
        (15.516, 0.6, (1.92286, 18.9)),  # 15
        (7.666, 0.38, None),
        (24.239, 1.45, (1.60311, 60.6)),
        (-10.876, d18, None),
        (-19.865, 0.5, (1.48749, 70.2)),
        (28.946, d20, None),  # 20
        (16.674, 2.0, (1.6968, 55.5)),
        (-105.806, 0.6, (1.72825, 28.5)),
        (-1363.916, d23, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.4, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8107171B2/embodiment-3")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
