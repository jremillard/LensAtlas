"""US8228616B2/embodiment-4: zoom lens, 17 elements, 4.23 to 6.06 mm, f/1.66 to 1.72. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d27, d32
    1: (4.23, 1.66, 35.63, 0.86, 48.52, 12.17, 5.83),
    2: (22.74, 2.34, 7.59, 35.32, 14.06, 8.63, 9.37),
    3: (75.98, 2.88, 2.28, 46.81, 2.57, 11.56, 6.44),
    4: (7.78, 1.81, 21.28, 16.94, 32.44, 10.74, 7.26),
    5: (42.57, 2.65, 4.07, 42.22, 7.17, 8.81, 9.19),
    6: (6.06, 1.72, 26.57, 10.97, 38.41, 11.33, 6.67),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    12: (-12.6122, 0.0, 4.65958e-05, 0.0, -1.16363e-07, 0.0, 1.22752e-09, 0.0, 3.93733e-12, 0.0, 4.06006e-14),
    23: (3.81596, 1.60154e-05, 0.0, -1.98853e-06, 0.0, -3.4279e-09, 0.0, 1.79254e-10, 0.0, -1.01638e-12, 0.0),
    24: (-5.12512, -9.64898e-06, 0.0, -3.88306e-06, 0.0, 2.43664e-08, 0.0, -7.74172e-11, 0.0, 0.0, 0.0),
    28: (0.180601, 0.0, 2.10564e-05, 0.0, -2.25859e-07, 0.0, 2.18844e-09, 0.0, 1.83482e-11, 0.0, 0.0),
    29: (-7.9105, 0.0, 3.1415e-05, 0.0, -2.10237e-07, 0.0, 2.36593e-09, 0.0, 1.9347e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d27, d32):
    """Surfaces 1 to 38: radius, thickness, (index, Abbe number)."""
    return [
        (291.874, 3.2, (1.84666, 23.9)),  # 1
        (79.033, 1.76, None),
        (103.67, 7.87, (1.56907, 71.3)),
        (-412.09, 0.2, None),
        (60.396, 8.61, (1.48749, 70.2)),  # 5
        (561.36, 0.2, None),
        (52.623, 4.55, (1.804, 46.6)),
        (114.825, d8, None),
        (69.01, 1.15, (2.0033, 28.3)),
        (10.931, 3.98, None),  # 10
        (183.808, 1.0, (1.6854, 52.3)),
        (31.93, 2.77, None),
        (-26.408, 0.85, (1.7725, 49.6)),
        (32.238, 1.04, None),
        (30.422, 3.1, (1.92286, 20.9)),  # 15
        (-46.949, d16, None),
        (INF, 2.73, None),  # 17: stop
        (91.135, 0.8, (1.883, 40.8)),
        (14.972, 4.2, (1.84666, 23.9)),
        (-24.965, 0.13, None),  # 20
        (-22.17, 0.8, (2.0033, 28.3)),
        (64.95, 4.75, None),
        (47.027, 3.6, (1.58313, 59.4)),
        (-26.551, 0.2, None),
        (-272.373, 2.0, (1.48749, 70.2)),  # 25
        (-35.0, 0.8, (1.80518, 25.4)),
        (-244.903, d27, None),
        (30.954, 3.6, (1.58313, 59.4)),
        (-48.512, 0.2, None),
        (90.035, 0.9, (1.92286, 18.9)),  # 30
        (28.177, 3.5, (1.51633, 64.1)),
        (-37.122, d32, None),
        (INF, 0.8, (1.5242, 60)),
        (INF, 2.43, (1.544, 70)),
        (INF, 1.5, None),  # 35
        (INF, 20.0, (1.58913, 61.1)),
        (INF, 0.5, (1.49831, 65.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8228616B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 32, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[31:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
