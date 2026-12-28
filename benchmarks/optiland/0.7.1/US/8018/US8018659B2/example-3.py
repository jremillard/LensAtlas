"""US8018659B2/example-3: zoom lens, 12 elements, 6.055 to 29.959 mm, f/3.06 to 5.9. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d12, d17, d19
    1: (6.05491, 3.0554, 36.6, 0.59584, 10.03824, 9.95642, 3.15969, 5.37101),
    2: (13.5341, 4.2313, 16.0, 5.29416, 5.33157, 5.35436, 7.87787, 5.25294),
    3: (29.95934, 5.9, 7.2, 9.235, 1.39909, 1.19839, 15.28821, 2.0007),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0593, 8.2003e-06, 1.681e-08, -3.756e-10),
    8: (-0.9593, 1.8122e-04, -5.2384e-06, 5.9665e-07),
    13: (-0.6152, 5.6835e-05, -5.1648e-06, 3.7552e-07),
    14: (-0.1858, 3.0748e-04, -7.5365e-06, 4.0155e-07),
    18: (0.0181, -9.9657e-05, 4.9173e-06, -1.8905e-06),
    20: (0.2476, -2.7484e-04, 2.0109e-05, 5.374e-07),
}  # fmt: skip


def rows(d6, d11, d12, d17, d19):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (26.4822, 1.0, (1.94595, 17.98)),  # 1
        (10.7172, 3.3, None),
        (INF, 11.5, (1.7725, 49.6)),
        (-41.1907, 0.2, None),
        (21.9544, 2.8, (1.7432, 49.34)),  # 5
        (-33.1, d6, None),
        (65.5477, 0.5, (1.83481, 42.71)),
        (11.1363, 1.5, None),
        (-13.5808, 0.5, (1.8061, 40.92)),
        (14.964, 1.7, (1.94595, 17.98)),  # 10
        (-189.2732, d11, None),
        (INF, d12, None),  # 12: stop
        (7.7357, 2.5, (1.83481, 42.71)),
        (-31.0488, 0.15, None),
        (11.3642, 1.3625, (1.6968, 55.53)),  # 15
        (-469.2304, 0.5, (2.00069, 25.46)),
        (5.9089, d17, None),
        (11.377, 1.6, (1.5254, 56.25)),
        (35.1726, d19, None),
        (-16.1163, 0.6, (2.14352, 17.77)),  # 20
        (62.3403, 2.0, (1.51633, 64.14)),
        (-8.4687, 1.0, None),
        (INF, 0.8675, (1.51633, 64.14)),
        (INF, 1.2996, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8018659B2/example-3")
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
