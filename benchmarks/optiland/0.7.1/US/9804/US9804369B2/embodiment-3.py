"""US9804369B2/embodiment-3: zoom lens, 12 elements, 4.76 to 132.9 mm, f/1.65 to 4. Optiland 0.7.1.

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
    1: (4.76, 1.65, 34.33, 0.6, 30.54, 11.81, 8.19),
    2: (43.3, 3.58, 4.29, 24.71, 6.44, 3.93, 16.07),
    3: (132.9, 4.0, 1.4, 30.0, 1.15, 17.95, 2.05),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7
    17: (-1.09931, 7.88892e-07, 0.0, 2.87708e-06, 0.0, 2.26419e-09),
    18: (-11.5637, -1.233e-05, 0.0, 3.64844e-06, 0.0, -1.41845e-08),
}  # fmt: skip


def rows(d7, d15, d20, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (60.034, 1.25, (1.85478, 24.8)),  # 1
        (36.361, 5.83, (1.497, 81.5)),
        (302.8, 0.15, None),
        (38.769, 3.75, (1.59522, 67.7)),
        (120.928, 0.1, None),  # 5
        (32.197, 2.96, (1.59522, 67.7)),
        (72.003, d7, None),
        (59.45, 0.5, (1.95375, 32.3)),
        (6.419, 2.12, None),
        (26.411, 0.45, (1.91082, 35.3)),  # 10
        (13.903, 1.81, None),
        (-14.972, 0.45, (1.91082, 35.3)),
        (74.173, 0.15, None),
        (20.961, 1.87, (1.95906, 17.5)),
        (-28.794, d15, None),  # 15
        (INF, 1.0, None),  # 16: stop
        (11.204, 4.81, (1.58313, 59.5)),
        (-25.488, 1.6, None),
        (22.684, 0.5, (2.00069, 25.5)),
        (10.786, d20, None),  # 20
        (19.694, 3.84, (1.60311, 60.6)),
        (-10.624, 0.5, (2.00069, 25.5)),
        (-17.536, d23, None),
        (INF, 1.5, (1.515, 70)),
        (INF, 3.8, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9804369B2/embodiment-3")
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
