"""US8018659B2/example-1: zoom lens, 12 elements, 6.05 to 29.96 mm, f/3.59 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d8, d13, d14, d19, d21
    1: (6.04963, 3.5859, 38.6, 0.60022, 8.8682, 6.80942, 4.27905, 5.04621),
    2: (13.53497, 3.8812, 15.7, 5.80542, 3.66202, 5.86043, 4.49257, 5.78484),
    3: (29.95969, 5.9, 7.2, 8.07375, 1.39477, 1.19818, 12.93804, 1.99849),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.3283, -4.4e-06, 6.0678e-08, -8.9615e-10),
    10: (-0.8898, -9.6527e-06, 5.433e-06, -8.3037e-08),
    15: (-0.5934, -5.4855e-05, 4.0626e-06, 3.1128e-07),
    16: (-0.7623, 4.8992e-04, -2.6005e-06, 4.3095e-07),
    20: (-0.7181, 2.4448e-04, -9.1778e-06, -3.281e-07),
    22: (3.5846, -3.4288e-04, 1.1625e-05, 1.7829e-07),
}  # fmt: skip


def rows(d8, d13, d14, d19, d21):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 1.0, (2.14352, 17.77)),  # 1
        (17.7707, 1.7, None),
        (INF, 9.8, (2.14352, 17.77)),
        (INF, 0.2, None),
        (36.7977, 1.8, (1.7432, 49.34)),  # 5
        (-26.1139, 0.15, None),
        (18.0524, 1.8, (1.8061, 40.92)),
        (-225.8693, d8, None),
        (-26.0381, 0.5, (1.83481, 42.71)),
        (12.3297, 1.1, None),  # 10
        (-15.8199, 0.5, (1.8061, 40.92)),
        (9.1954, 1.5, (1.94595, 17.98)),
        (175.498, d13, None),
        (INF, d14, None),  # 14: stop
        (6.2983, 2.5, (1.83481, 42.71)),  # 15
        (-20.9769, 0.15, None),
        (11.8057, 1.6, (1.6968, 55.53)),
        (-25.4996, 0.5, (2.00069, 25.46)),
        (4.4488, d19, None),
        (13.7404, 1.6, (1.5254, 56.25)),  # 20
        (-285.2486, d21, None),
        (-36.6327, 0.6, (2.14352, 17.77)),
        (42.8739, 2.0, (1.51633, 64.14)),
        (-9.1931, 0.6, None),
        (INF, 0.8, (1.51633, 64.14)),  # 25
        (INF, 0.9996, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8018659B2/example-1")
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
