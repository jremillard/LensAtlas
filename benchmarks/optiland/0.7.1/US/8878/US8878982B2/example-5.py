"""US8878982B2/example-5: zoom lens, 16 elements, 3.59 to 36.05 mm, f/1.4 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d27, d30, d32
    1: (3.59, 1.4, 35.4, 1.11, 10.0, 17.15, 6.76, 1.5, 3.99859),
    2: (14.03, 2.58, 9.15, 17.49, 4.58, 6.19, 2.88, 5.37, 4.007423),
    3: (36.05, 3.0, 3.57, 23.25, 2.5, 2.5, 3.34, 4.92, 4.000415),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, -1.937e-04, 1.968e-07, -1.475e-08),
    24: (0.0, 8.161e-06, -2.229e-07, 0.0),
}  # fmt: skip


def rows(d7, d15, d16, d27, d30, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (-445.578, 1.4, (2.00069, 25.5)),  # 1
        (45.403, 4.63, (1.6968, 55.5)),
        (-113.613, 0.15, None),
        (48.425, 2.47, (1.804, 46.6)),
        (183.964, 0.15, None),  # 5
        (28.615, 3.09, (1.804, 46.6)),
        (78.172, d7, None),
        (-299.776, 0.8, (1.883, 40.8)),
        (6.454, 1.93, None),
        (-40.545, 0.6, (1.83481, 42.7)),  # 10
        (30.252, 1.39, None),
        (-9.815, 0.6, (2.001, 29.1)),
        (-30.952, 0.16, None),
        (84.51, 2.0, (1.94595, 18)),
        (-15.051, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (32.773, 3.33, (1.58313, 59.4)),
        (-24.703, 0.15, None),
        (-182.27, 2.4, (1.48749, 70.2)),
        (-32.549, 0.3, None),  # 20
        (26.751, 0.8, (2.00069, 25.5)),
        (12.48, 2.54, None),
        (21.274, 5.2, (1.58313, 59.4)),
        (-12.75, 1.78, None),
        (32.027, 1.12, (1.92286, 18.9)),  # 25
        (109.308, 0.8, (1.91082, 35.3)),
        (11.929, d27, None),
        (11.11, 4.24, (1.59282, 68.6)),
        (-14.053, 0.8, (1.92286, 18.9)),
        (-33.885, d30, None),  # 30
        (INF, 2.0, (1.51633, 64.1)),
        (INF, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8878982B2/example-5")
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
