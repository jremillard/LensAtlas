"""US8284498B2/example-4: zoom lens, 12 elements, 4.53 to 44.31 mm, f/1.85 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d20, d23
    1: (4.53, 1.85, 37.49, 0.68, 21.09, 15.74, 5.91, 7.07),
    2: (21.95, 2.62, 8.99, 21.09, 5.35, 5.05, 5.51, 13.5),
    3: (44.31, 2.88, 4.48, 28.26, 2.7, 2.35, 3.6, 13.59),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-1.46246, 3.98811e-05, -2.10269e-09, 1.1402e-11),
    19: (-0.997784, -4.36903e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d23):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (55.796, 1.8, (1.84666, 23.9)),  # 1
        (32.207, 6.5, (1.60311, 60.6)),
        (889.522, 0.2, None),
        (32.514, 3.26, (1.6968, 55.5)),
        (89.238, d5, None),  # 5
        (70.612, 1.0, (1.883, 40.8)),
        (8.16, 3.96, None),
        (169.349, 0.85, (1.8061, 33.3)),
        (17.698, 2.08, None),
        (-27.858, 0.8, (1.804, 46.6)),  # 10
        (86.365, 0.09, None),
        (23.231, 2.33, (1.92286, 18.9)),
        (-66.34, d13, None),
        (INF, d14, None),  # 14: stop
        (12.888, 2.94, (1.58313, 59.4)),  # 15
        (-151.329, 5.31, None),
        (1337.235, 0.8, (1.80518, 25.4)),
        (14.239, 0.19, None),
        (16.466, 2.44, (1.58313, 59.4)),
        (-30.911, d20, None),  # 20
        (22.924, 2.21, (1.6968, 55.5)),
        (-28.432, 0.8, (1.84666, 23.9)),
        (-115.18, d23, None),
        (INF, 0.19, (1.544, 60)),
        (INF, 0.26, (1.544, 60)),  # 25
        (INF, 0.8, (1.514, 70)),
        (INF, 0.19, (1.544, 60)),
        (INF, 1.0, None),
        (INF, 0.5, (1.49, 70)),
        (INF, 1.0, None),  # 30
        (INF, -0.01, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8284498B2/example-4")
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
