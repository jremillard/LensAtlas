"""US7940473B2/example-3: zoom lens, 12 elements, 5.18 to 81.78 mm, f/1.65 to 3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d20, d23, d30
    1: (5.18, 1.65, 30.1, 0.6, 27.22139, 6.21235, 8.56027, 0.671757),
    2: (26.4, 2.87, 6.37, 19.73, 8.091, 2.15, 12.623, 0.673177),
    3: (81.78, 3.3, 2.1, 26.451, 1.37, 10.502, 4.271, 0.673221),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.946, 9.11e-05, 2.83e-07, 8e-09, 1.6e-11),
    19: (-0.459, -2.18e-04, -7.46e-07, -5.05e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d20, d23, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (62.395, 1.6, (1.84666, 23.8)),  # 1
        (30.48, 6.051, (1.60311, 60.6)),
        (-207.268, 0.2, None),
        (25.255, 3.306, (1.713, 53.9)),
        (58.693, d5, None),  # 5
        (62.427, 0.75, (1.883, 40.8)),
        (7.066, 2.034, None),
        (23.199, 0.7, (1.883, 40.8)),
        (14.959, 1.789, None),
        (-20.195, 0.65, (1.713, 53.9)),  # 10
        (50.432, 0.091, None),
        (16.95, 1.666, (1.92286, 18.9)),
        (1486.433, d13, None),
        (INF, 1.95, None),  # 14: stop
        (10.531, 3.036, (1.6935, 53.2)),  # 15
        (45.79, 3.186, None),
        (177.963, 0.6, (1.84666, 23.8)),
        (15.765, 0.595, None),
        (19.774, 2.5, (1.58313, 59.4)),
        (-135.888, d20, None),  # 20
        (17.521, 2.878, (1.65844, 50.9)),
        (-12.281, 0.6, (1.84666, 23.8)),
        (-30.482, d23, None),
        (INF, 0.31, (1.544, 60)),
        (INF, 1.0, (1.514, 70)),  # 25
        (INF, 0.26, (1.544, 60)),
        (INF, 0.31, (1.544, 60)),
        (INF, 1.154, None),
        (INF, 0.5, (1.49, 70)),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7940473B2/example-3")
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
