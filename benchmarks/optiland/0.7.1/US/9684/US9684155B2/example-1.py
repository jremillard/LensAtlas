"""US9684155B2/example-1: zoom lens, 16 elements, 11.33 to 23.28 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d12, d13, d14, d20, d30
    1: (11.33, 4.12, 62.36, 26.47, 9.51, 1.74, 3.29, 39.88),
    2: (17.32, 4.12, 51.32, 7.95, 6.65, 1.51, 3.52, 52.64),
    3: (23.28, 4.12, 42.9, 0.51, 3.8, 1.29, 3.74, 65.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 5.07039e-06, -3.66524e-09, 2.14684e-12, -1.59746e-16, -3.49877e-19, 1.41029e-22),
    4: (-3.08703, 3.79875e-05, -6.27286e-08, 1.2997e-11, 1.49707e-14, 0.0, 0.0),
    6: (0.0, 1.15171e-05, -2.29358e-09, 2.08815e-10, -7.57344e-13, 1.20672e-15, 0.0),
    30: (0.0, 1.96961e-05, 3.33943e-08, 2.90343e-11, -2.002e-13, 7.23046e-15, 0.0),
}  # fmt: skip


def rows(d12, d13, d14, d20, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (100.402, 3.1, (1.7725, 49.6)),  # 1
        (32.787, 10.7, None),
        (42.207, 3.2, (1.58443, 59.4)),
        (20.133, 10.96, None),
        (100.037, 2.6, (1.85, 40.3)),  # 5
        (47.753, 5.77, None),
        (313.541, 1.3, (1.59522, 67.7)),
        (24.146, 7.54, None),
        (-76.811, 1.15, (1.43875, 94.9)),
        (64.103, 0.89, None),  # 10
        (39.327, 6.4, (1.72047, 34.7)),
        (-123.615, d12, None),
        (INF, d13, None),
        (INF, d14, None),  # 14: stop
        (20.914, 1.1, (2.001, 29.1)),  # 15
        (15.6, 7.47, (1.57501, 41.5)),
        (-34.531, 2.04, None),
        (-26.292, 0.9, (1.91082, 35.3)),
        (68.346, 2.28, (1.80518, 25.4)),
        (-87.663, d20, None),  # 20
        (INF, 0.0, None),
        (29.727, 0.95, (1.883, 40.8)),
        (14.164, 6.33, (1.51742, 52.4)),
        (-97.092, 0.95, (1.83481, 42.7)),
        (117.819, 0.15, None),  # 25
        (22.677, 6.42, (1.497, 81.5)),
        (-27.253, 0.2, None),
        (-210.616, 1.1, (1.883, 40.8)),
        (16.507, 7.0, (1.58313, 59.4)),
        (-89.025, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9684155B2/example-1")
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
