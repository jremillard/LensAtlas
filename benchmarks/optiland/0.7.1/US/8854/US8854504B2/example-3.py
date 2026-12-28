"""US8854504B2/example-3: zoom lens, 10 elements, 18.54 to 53.93 mm, f/3.57 to 5.88. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d9, d13, d15, d19
    1: (18.54, 3.57, 36.38, 33.08, 4.24, 2.96, 8.28, 18.5),
    2: (34.69, 4.66, 21.49, 12.54, 4.4, 4.17, 7.08, 32.68),
    3: (53.93, 5.88, 14.21, 3.75, 6.33, 5.68, 5.57, 48.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -7.43107e-06, 7.37782e-08, 7.18334e-09, 0.0),
    17: (0.0, 4.44035e-05, 2.78931e-07, 1.27927e-08, -3.90848e-11),
}  # fmt: skip


def rows(d6, d9, d13, d15, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (63.836, 1.6, (1.83481, 42.7)),  # 1
        (19.975, 4.21, None),
        (76.003, 1.2, (1.65844, 50.9)),
        (19.85, 1.44, None),
        (20.861, 3.02, (2.00272, 19.3)),  # 5
        (31.417, d6, None),
        (45.751, 2.27, (1.51633, 64.1)),
        (-54.098, 0.7, (1.7552, 27.5)),
        (-58.643, d9, None),
        (11.418, 0.95, (1.84666, 23.8)),  # 10
        (8.78, 5.68, (1.48749, 70.2)),
        (1490.785, 1.0, None),
        (INF, d13, None),  # 13: stop
        (-75.28, 1.8, (1.73077, 40.5)),
        (33.791, d15, None),  # 15
        (-8.925, 1.3, (1.58313, 59.4)),
        (-12.208, 0.5, None),
        (42.016, 3.08, (1.58144, 40.8)),
        (-57.056, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8854504B2/example-3")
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
