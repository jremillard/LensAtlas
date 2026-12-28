"""US8649105B2/example-1: zoom lens, 13 elements, 5.13 to 5.83 mm, f/3.4 to 3.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d24, d26, d28
    1: (5.13, 3.4, 33.31, 0.6, 6.02, 13.66, 1.48, 7.17, 7.9),
    2: (11.5, 4.69, 18.62, 4.17, 3.54, 6.22, 8.92, 9.28, 5.78),
    3: (48.74, 5.74, 4.55, 15.48, 1.06, 0.3, 14.84, 9.85, 5.21),
    4: (36.04, 5.27, 6.14, 13.88, 1.31, 0.65, 14.49, 6.83, 8.24),
    5: (5.83, 3.62, 30.9, 0.89, 5.52, 12.36, 2.78, 7.92, 7.15),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-0.171269, -2.50781e-05, 0.0, 0.0),
    16: (-1.71698, 9.69184e-05, -1.0104e-06, 1.76003e-08),
    17: (17.979, 5.87754e-06, 0.0, 0.0),
    21: (6.18823, -7.36522e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d15, d24, d26, d28):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (34.069, 1.0, (1.84666, 23.9)),  # 1
        (19.659, 4.0, (1.60311, 60.6)),
        (120.229, 0.1, None),
        (20.434, 2.5, (1.6968, 55.5)),
        (73.395, d5, None),  # 5
        (327.566, 0.8, (1.84954, 40.1)),
        (5.888, 4.0, None),
        (-12.349, 0.6, (1.883, 40.8)),
        (45.742, 0.1, None),
        (22.231, 2.1, (1.94595, 18)),  # 10
        (-23.709, d11, None),
        (INF, 8.5, (1.834, 37.2)),
        (INF, 0.8, None),
        (-16.68, 0.6, (1.80518, 25.4)),
        (-23.146, d15, None),  # 15
        (9.602, 2.3, (1.55332, 71.7)),
        (-39.48, 1.0, None),
        (INF, 1.0, None),  # 18: stop
        (11.792, 0.7, (1.84666, 23.9)),
        (7.863, 0.7, None),  # 20
        (28.35, 2.0, (1.55332, 71.7)),
        (-7.457, 0.6, (1.7725, 49.6)),
        (-16.922, 0.35, None),
        (INF, d24, None),
        (-23.266, 0.7, (1.48749, 70.2)),  # 25
        (57.732, d26, None),
        (15.839, 2.6, (1.48749, 70.2)),
        (-30.026, d28, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 1.0, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8649105B2/example-1")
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
