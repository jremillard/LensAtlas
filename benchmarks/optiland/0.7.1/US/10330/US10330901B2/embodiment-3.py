"""US10330901B2/embodiment-3: zoom lens, 13 elements, 4.53 to 35.72 mm, f/1.65 to 5. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d16, d20, d25
    1: (4.53, 1.65, 67.6, 48.38, 2.88, 1.76, 7.96),
    2: (10.06, 2.75, 30.5, 30.33, 5.4, 22.1, 3.13),
    3: (35.72, 5.0, 8.59, 3.27, 21.63, 32.95, 3.13),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.817693, 9.93822e-06, -1.05638e-07, 2.47774e-09, -1.65865e-12),
    11: (0.0, 3.43433e-05, -1.23121e-07, 2.38719e-09, 0.0),
    17: (0.0, -4.60533e-05, 2.55474e-06, -3.99155e-08, 0.0),
    18: (1.38096, -8.97568e-05, 1.90093e-06, -3.42449e-08, 0.0),
}  # fmt: skip


def rows(d8, d16, d20, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (30.07, 1.9, (1.91082, 35.3)),  # 1
        (18.85, 7.76, None),
        (40.829, 1.2, (1.7725, 49.6)),
        (14.396, 10.26, None),
        (-43.669, 1.0, (1.59522, 67.7)),  # 5
        (46.375, 0.11, None),
        (29.53, 2.16, (1.99692, 16.4)),
        (52.638, d8, None),
        (INF, 1.0, None),  # 9: stop
        (21.027, 3.93, (1.88202, 37.2)),  # 10
        (-72.219, 1.74, None),
        (32.095, 1.94, (1.59522, 67.7)),
        (-92.409, 0.5, (1.85478, 24.8)),
        (15.628, 1.18, None),
        (24.058, 3.25, (1.497, 81.5)),  # 15
        (-20.558, d16, None),
        (-15.753, 0.5, (1.6935, 53.2)),
        (22.352, 4.25, None),
        (-29.079, 2.54, (1.6968, 55.5)),
        (-13.891, d20, None),  # 20
        (18.294, 3.86, (1.59522, 67.7)),
        (568.155, 0.11, None),
        (51.026, 3.84, (1.59522, 67.7)),
        (-23.614, 0.55, (1.84666, 23.9)),
        (-72.348, d25, None),  # 25
        (INF, 1.75, (1.51633, 64.1)),
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10330901B2/embodiment-3")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
