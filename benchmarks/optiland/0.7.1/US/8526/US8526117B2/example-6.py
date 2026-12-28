"""US8526117B2/example-6: zoom lens, 14 elements, 3.86 to 36.97 mm, f/1.85 to 3.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d20, d23, d26
    1: (3.86, 1.85, 41.97, 1.0, 15.48, 25.39, 2.3, 8.25, 3.96),
    2: (10.09, 3.37, 18.99, 13.34, 5.34, 19.54, 5.95, 10.09, 2.12),
    3: (36.97, 3.9, 5.37, 17.68, 2.5, 2.5, 21.49, 10.27, 1.94),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.400925, -3.30097e-05, 3.5985e-07, -3.12207e-10),
    16: (0.0, 1.01427e-04, 2.01032e-07, 0.0),
    23: (0.0, 5.1038e-05, -3.13574e-07, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d23, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (68.778, 1.3, (1.84666, 23.8)),  # 1
        (33.445, 7.25, (1.51633, 64.1)),
        (364.781, 0.15, None),
        (27.177, 4.52, (1.804, 46.6)),
        (75.983, d5, None),  # 5
        (40.721, 0.9, (1.883, 40.8)),
        (7.468, 4.19, None),
        (-84.784, 0.9, (1.83481, 42.7)),
        (30.882, 1.72, None),
        (-21.404, 0.8, (1.83481, 42.7)),  # 10
        (47.855, 0.15, None),
        (25.992, 2.44, (1.94595, 18)),
        (-59.415, d13, None),
        (INF, d14, None),  # 14: stop
        (14.11, 4.18, (1.58313, 59.4)),  # 15
        (-27.514, 2.25, None),
        (63.696, 0.8, (1.84666, 23.8)),
        (13.233, 0.44, None),
        (15.794, 4.37, (1.48749, 70.2)),
        (-14.87, d20, None),  # 20
        (-25.983, 1.1, (1.84666, 23.8)),
        (-11.548, 0.7, (1.58313, 59.4)),
        (13.43, d23, None),
        (15.449, 3.49, (1.713, 53.9)),
        (-10.281, 0.8, (1.94595, 18)),  # 25
        (-23.843, d26, None),
        (INF, 1.94, (1.51633, 64.1)),
        (INF, 1.97, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8526117B2/example-6")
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
