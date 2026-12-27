"""US8411368B2/example-7: zoom lens, 17 elements, 7.224 to 13.585 mm, f/4.06 to 4.08. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d10, d14, d24, d26, d29
    1: (7.2243, 4.06339, 59.0597, 19.9455, 2.67, 3.0288, 5.2884, 15.305849),
    2: (9.8927, 3.88367, None, 9.937, 2.48, 2.3581, 11.0458, 15.313755),
    3: (13.5855, 4.08364, None, 2.6861, 1.4, 2.2278, 17.7148, 15.327661),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.235976, 5.47891e-06, -1.5017e-09, -1.08127e-11, 6.68891e-15, -1.45786e-17),
    7: (-1.25675, 2.76324e-05, 6.29138e-08, -1.42803e-11, 2.94442e-13, -2.03884e-15),
    29: (0.0254186, 6.83869e-05, 8.18446e-08, 7.76681e-10, -1.11959e-12, -7.22409e-16),
}  # fmt: skip


def rows(d10, d14, d24, d26, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (34.9826, 2.0, (1.83481, 42.7)),  # 1
        (20.9107, 0.1, (1.51358, 51.5)),
        (20.1054, 5.2477, None),
        (28.165, 1.8, (1.8042, 46.5)),
        (17.4095, 3.0175, None),  # 5
        (22.9407, 1.7, (1.808, 40.9)),
        (12.3329, 7.5841, None),
        (-76.201, 0.9982, (1.497, 81.6)),
        (20.0608, 3.7903, (1.8061, 33.3)),
        (92.4401, d10, None),  # 10
        (21.6448, 0.6965, (1.744, 44.8)),
        (6.3493, 3.285, (1.68893, 31.2)),
        (219.858, 1.8403, None),
        (INF, d14, None),  # 14: stop
        (193.1305, 0.7, (1.84666, 23.8)),  # 15
        (12.6821, 2.6848, (1.5168, 64.2)),
        (-17.2771, 0.971, None),
        (-9.7, 0.8073, (1.51742, 52.1)),
        (INF, 3.0391, (1.51742, 52.1)),
        (-18.2892, 0.1995, None),  # 20
        (-43.0211, 1.6964, (1.497, 81.6)),
        (-20.2508, 0.2702, None),
        (49.4067, 3.1407, (1.497, 81.6)),
        (-18.1515, d24, None),
        (28.936, 0.9604, (1.51742, 52.1)),  # 25
        (18.5351, d26, None),
        (-1362.7028, 0.9009, (1.80518, 25.5)),
        (42.3953, 2.8207, (1.523, 70.1)),
        (-29.1731, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8411368B2/example-7")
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
