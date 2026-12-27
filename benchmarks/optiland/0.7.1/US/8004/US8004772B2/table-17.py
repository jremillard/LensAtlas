"""US8004772B2/table-17: zoom lens, 8 elements, 5.118 to 23.599 mm, f/2.91 to 6.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d19
    1: (5.1178, 2.90501, 39.2002, 14.1, 2.4138, 4.1974, 0.410453),
    2: (11.0963, 4.68134, None, 4.7084, 9.8111, 3.3942, 0.370928),
    3: (23.5995, 6.13237, None, 0.2, 22.8264, 2.5393, 0.371991),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.57344, 7.4634e-04, 1.88232e-06, -3.37126e-06, 2.89498e-07, -9.69126e-09, 1.14218e-10),
    3: (0.0, 6.08925e-05, 2.83846e-06, -2.14698e-06, 1.72132e-07, -5.49899e-09, 6.19799e-11),
    5: (0.0, -5.98636e-04, -2.84764e-06, -8.39427e-06, 2.21918e-06, -2.87429e-07, 1.45836e-08),
    14: (0.0, -1.30794e-04, -9.53762e-06, -1.31083e-06, 1.80961e-07, -4.51916e-09, 0.0),
    15: (0.0, 1.09118e-04, -3.68938e-05, 2.09767e-06, -3.35203e-08, 5.6869e-10, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (126.426, 1.06, (1.86, 40.6)),  # 1
        (5.727, 1.537, None),
        (8.958, 1.776, (1.99537, 20.7)),
        (17.36, d4, None),
        (5.194, 1.561, (1.80434, 40.8)),  # 5
        (377.109, 0.3, None),
        (17.421, 1.066, (1.72916, 54.7)),
        (-13.83, 0.01, (1.56732, 42.8)),
        (-13.83, 0.4, (1.76182, 26.6)),
        (4.0, 0.583, None),  # 10
        (19.733, 1.077, (1.6968, 55.5)),
        (-23.727, 0.4, None),
        (INF, d13, None),  # 13: stop
        (-1047.513, 1.407, (1.74993, 45.4)),
        (-14.887, d15, None),  # 15
        (INF, 0.28, (1.5168, 64.2)),
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004772B2/table-17")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
