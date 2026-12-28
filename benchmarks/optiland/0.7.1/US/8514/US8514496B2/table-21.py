"""US8514496B2/table-21: zoom lens, 14 elements, 18.6 to 131.83 mm, f/3.6 to 5.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d21, d26
    1: (18.6, 3.6, 38.35, 2.5, 19.392, 7.397, 36.820009),
    2: (70.08, 5.2, 11.16, 32.793, 6.64, 2.442, 60.703874),
    3: (131.83, 5.81, 6.01, 44.107, 1.946, 1.9, 69.641398),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.278e-05, -8.984e-08, 2.257e-10, -1.012e-13),
    26: (0.0, 5.045e-05, 1.998e-07, 5.18e-10, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (139.583, 1.8, (1.84666, 23.8)),  # 1
        (61.443, 7.709, (1.5168, 64.2)),
        (-439.811, 0.15, None),
        (50.391, 5.008, (1.7725, 49.6)),
        (149.603, d5, None),  # 5
        (5919.346, 0.2, (1.52972, 42.7)),
        (187.094, 1.25, (1.83481, 42.7)),
        (12.54, 5.27, None),
        (-39.288, 1.22, (1.83481, 42.7)),
        (49.013, 0.5, None),  # 10
        (29.258, 3.68, (1.84666, 23.8)),
        (-29.258, 0.685, None),
        (-19.62, 1.25, (1.7725, 49.6)),
        (-111.613, d14, None),
        (INF, 0.7, None),  # 15: stop
        (57.787, 2.282, (1.48749, 70.4)),
        (-57.787, 0.5, None),
        (22.604, 3.437, (1.48749, 70.4)),
        (-186.802, 0.657, None),
        (-40.215, 1.3, (1.70154, 41.2)),  # 20
        (267.58, d21, None),
        (20.484, 5.317, (1.497, 81.6)),
        (-43.744, 1.916, None),
        (-168.751, 1.5, (1.8044, 39.6)),
        (14.905, 4.514, (1.58913, 61.2)),  # 25
        (-144.92, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8514496B2/table-21")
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
