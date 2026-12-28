"""US8526117B2/example-5: zoom lens, 14 elements, 5.01 to 74.89 mm, f/1.85 to 3.8. Optiland 0.7.1.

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
    1: (5.01, 1.85, 34.72, 1.32, 15.68, 28.77, 2.3, 9.14, 7.02),
    2: (20.71, 3.29, 9.52, 13.81, 5.39, 19.24, 9.63, 14.02, 2.14),
    3: (74.89, 3.8, 2.65, 18.2, 2.5, 2.5, 24.87, 14.15, 2.01),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.212743, -2.89364e-05, 3.60505e-08, -4.99977e-10),
    16: (0.0, 5.198e-05, 1.29888e-07, 0.0),
    23: (0.0, 4.81034e-05, -5.23276e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d23, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (53.988, 1.3, (1.84666, 23.8)),  # 1
        (27.921, 7.21, (1.51633, 64.1)),
        (58650.511, 0.15, None),
        (26.274, 4.1, (1.804, 46.6)),
        (92.993, d5, None),  # 5
        (108.709, 0.9, (1.883, 40.8)),
        (8.733, 3.67, None),
        (-255.028, 0.9, (1.83481, 42.7)),
        (31.082, 2.03, None),
        (-20.217, 0.8, (1.83481, 42.7)),  # 10
        (143.249, 0.15, None),
        (34.787, 2.58, (1.94595, 18)),
        (-47.845, d13, None),
        (INF, d14, None),  # 14: stop
        (13.587, 3.86, (1.58313, 59.4)),  # 15
        (-130.486, 2.58, None),
        (30.426, 0.83, (1.84666, 23.8)),
        (11.592, 0.37, None),
        (13.977, 3.46, (1.48749, 70.2)),
        (-24.643, d20, None),  # 20
        (-31.192, 1.17, (1.84666, 23.8)),
        (-13.69, 0.7, (1.58313, 59.4)),
        (26.776, d23, None),
        (24.699, 3.26, (1.713, 53.9)),
        (-12.504, 0.8, (1.94595, 18)),  # 25
        (-25.293, d26, None),
        (INF, 1.94, (1.51633, 64.1)),
        (INF, 1.98, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8526117B2/example-5")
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
