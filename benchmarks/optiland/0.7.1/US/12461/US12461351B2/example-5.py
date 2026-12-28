"""US12461351B2/example-5: zoom lens, 22 elements, 31.2 to 89.85 mm, f/1.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d14, d21, d23, d26
    1: (31.2, 1.51, 25.38, 0.8, 29.28, 9.29, 26.24),
    2: (49.8, 1.51, 16.55, 28.19, 8.15, 11.26, 18.0),
    3: (89.85, 1.51, 9.35, 55.59, 3.94, 2.12, 3.95),
}

ASPHERES = {  # surface: K, A4, A6, A8
    26: (0.0, 1.15159e-06, -1.41454e-10, 8.77973e-14),
}  # fmt: skip


def rows(d14, d21, d23, d26):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (516.54, 9.64, (1.54072, 47.2)),  # 1
        (-222.109, 0.2, None),
        (-373.732, 3.0, (1.64, 60.1)),
        (125.124, 29.41, None),
        (-132.505, 2.4, (1.7725, 49.6)),  # 5
        (263.081, 3.97, (1.92286, 18.9)),
        (1651.195, 1.37, None),
        (581.972, 7.62, (1.713, 53.9)),
        (-138.468, 0.3, None),
        (195.533, 2.5, (1.85478, 24.8)),  # 10
        (77.806, 12.48, (1.43875, 94.7)),
        (-241.835, 0.2, None),
        (75.207, 9.54, (1.713, 53.9)),
        (548.991, d14, None),
        (201.621, 1.5, (1.43875, 94.7)),  # 15
        (38.116, 5.5, None),
        (-764.821, 1.5, (1.65412, 39.7)),
        (40.468, 4.93, (1.85478, 24.8)),
        (119.528, 4.49, None),
        (-62.581, 1.5, (1.883, 40.8)),  # 20
        (-170.328, d21, None),
        (-63.927, 1.5, (1.497, 81.5)),
        (291.433, d23, None),
        (INF, 1.38, None),  # 24: stop
        (86.002, 6.61, (1.95375, 32.3)),  # 25
        (-214.142, d26, None),
        (68.275, 1.5, (1.85478, 24.8)),
        (29.252, 11.55, (1.43875, 94.7)),
        (-1316.992, 0.2, None),
        (136.41, 7.78, (1.53775, 74.7)),  # 30
        (-65.565, 3.18, None),
        (-41.581, 1.5, (1.67983, 31.6)),
        (50.29, 15.34, (1.85721, 42.6)),
        (-53.432, 0.19, None),
        (51.61, 10.9, (1.89286, 20.4)),  # 35
        (-52.319, 1.3, (1.85478, 24.8)),
        (29.154, 2.61, None),
        (45.307, 5.31, (1.51815, 78.9)),
        (242.768, 42.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12461351B2/example-5")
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
