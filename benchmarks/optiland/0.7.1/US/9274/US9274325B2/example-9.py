"""US9274325B2/example-9: zoom lens, 17 elements, 55 to 245 mm, f/4.5 to 6.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d23, d26, d29
    1: (55.0, 4.5, 13.95, 1.17, 16.6, 3.96, 16.03, 18.0),
    2: (134.0, 5.29, 5.82, 41.84, 4.99, 7.23, 17.73, 21.16),
    3: (245.0, 6.45, 3.19, 55.87, 0.88, 2.1, 22.53, 39.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, 2.04336e-06, 4.24691e-09, 4.27758e-12, 0.0, 0.0),
    17: (0.0, -7.77587e-05, 3.76104e-07, 6.7524e-09, 3.55612e-11, -4.05035e-13),
    18: (0.0, -4.21165e-07, 5.40618e-07, 8.15067e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d23, d26, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (68.432, 3.06, (1.497, 81.5)),  # 1
        (168.04, 0.2, None),
        (78.052, 1.5, (1.83481, 42.7)),
        (43.199, 6.58, (1.497, 81.5)),
        (-361.938, d5, None),  # 5
        (-193.489, 0.9, (1.804, 46.6)),
        (19.964, 2.7, (1.92286, 18.9)),
        (40.752, 2.26, None),
        (-30.12, 0.9, (1.883, 40.8)),
        (-129.085, d10, None),  # 10
        (26.148, 2.81, (1.73077, 40.5)),
        (-1721.11, 7.13, None),
        (16.672, 5.0, (1.497, 81.5)),
        (-40.477, 0.9, (1.84666, 23.9)),
        (34.745, 2.9, None),  # 15
        (INF, 3.1, None),  # 16: stop
        (61.848, 1.62, (1.58313, 59.4)),
        (-90.7, 3.5, None),
        (-57.844, 1.81, (1.8061, 33.3)),
        (-17.841, 0.6, (1.6935, 53.2)),  # 20
        (34.829, 5.14, None),
        (25.894, 2.65, (1.48749, 70.2)),
        (-24.704, d23, None),
        (195.568, 0.6, (1.59522, 67.7)),
        (16.216, 1.13, (1.8, 29.8)),  # 25
        (18.168, d26, None),
        (-39.688, 3.08, (1.70154, 41.2)),
        (-14.057, 1.0, (1.59522, 67.7)),
        (-69.193, d29, None),
        (INF, 1.7, (1.51633, 64.1)),  # 30
        (INF, 1.45, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9274325B2/example-9")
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
