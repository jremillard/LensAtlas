"""US10594944B2/embodiment-3: zoom lens, 18 elements, 24.7 to 114.99 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d6, d14, d23, d29, d34
    1: (24.7, 4.12, 41.21, 2.52, 23.45, 2.0, 7.86, 37.88),
    2: (50.0, 4.12, 23.4, 22.24, 10.51, 5.77, 4.09, 46.94),
    3: (114.99, 4.12, 10.66, 43.51, 1.4, 8.86, 1.0, 61.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 9.75944e-06, -2.20135e-08, 4.80283e-11, 8.65193e-15),
    8: (0.0, -2.64921e-06, -3.44175e-08, 4.10905e-11, -5.13889e-13),
    22: (0.0, -1.27213e-05, 1.7192e-09, 1.78439e-11, 1.15123e-13),
    26: (0.0, -5.30386e-06, 1.17191e-08, 1.27946e-11, -1.04782e-13),
    30: (0.0, -6.9079e-06, 6.91316e-09, 2.46451e-11, -6.23289e-14),
}  # fmt: skip


def rows(d6, d14, d23, d29, d34):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 1.65, None),  # 1
        (166.778, 1.8, (1.92286, 20.9)),
        (84.075, 8.06, (1.6968, 55.5)),
        (2992.036, 0.15, None),
        (52.903, 6.03, (1.7725, 49.6)),  # 5
        (95.507, d6, None),
        (108.805, 1.2, (1.854, 40.4)),
        (14.817, 7.71, None),
        (-31.872, 1.0, (1.91082, 35.3)),
        (74.348, 0.15, None),  # 10
        (46.576, 4.81, (1.89286, 20.4)),
        (-40.474, 1.33, None),
        (-21.744, 1.2, (1.90043, 37.4)),
        (-31.301, d14, None),
        (INF, 0.0, None),  # 15
        (34.171, 3.45, (1.497, 81.5)),
        (276.967, 1.27, None),
        (INF, 0.02, None),  # 18: stop
        (27.12, 1.3, (2.00069, 25.5)),
        (16.666, 8.59, (1.59522, 67.7)),  # 20
        (-83.122, 0.15, None),
        (70.781, 4.02, (1.58313, 59.4)),
        (-73.314, d23, None),
        (-52.048, 3.38, (1.84666, 23.9)),
        (-16.921, 0.8, (1.7725, 49.5)),  # 25
        (48.547, 2.91, None),
        (-74.465, 1.61, (1.738, 32.3)),
        (-49.815, 1.0, (1.6968, 55.5)),
        (575.566, d29, None),
        (94.645, 6.4, (1.58313, 59.4)),  # 30
        (-25.902, 0.15, None),
        (-155.181, 7.02, (1.53775, 74.7)),
        (-19.216, 2.0, (2.00069, 25.5)),
        (-48.362, d34, None),
        (INF, 1.2, (1.51633, 64.1)),  # 35
        (INF, 3.33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10594944B2/embodiment-3")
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
    # From surface 34, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[33:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
