"""US8446511B2/example-2: zoom lens, 12 elements, 14.279 to 40.649 mm, f/3.52 to 5.76. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d19, d22
    1: (14.27926, 3.521, 42.05, 1.05836, 26.03096, 9.89578, 1.41294, 13.18859),
    2: (24.22818, 3.6928, None, 12.42282, 4.86906, 13.84712, 1.11656, 19.38467),
    3: (40.64942, 5.7579, None, 16.86721, 3.51074, 1.52108, 2.23423, 27.4414),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -2.5976e-07, -1.7971e-08, 8.0384e-11, 0.0),
    11: (0.0, -5.9689e-06, -4.7338e-08, -1.5467e-10, 1.1302e-12),
    14: (0.0, -4.8253e-05, -5.603e-08, -4.4899e-10, 0.0),
    15: (0.0, 8.5204e-05, -3.5979e-07, 8.8359e-10, 0.0),
    22: (0.0, -2.1364e-06, 1.0987e-07, 4.0071e-10, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d19, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (89.3405, 1.5, (1.94595, 17.98)),  # 1
        (70.7392, 4.5, (1.6968, 55.53)),
        (-941.2812, d3, None),
        (2092.0128, 1.2, (1.83481, 42.71)),
        (15.9497, 6.3742, None),  # 5
        (-304.5423, 1.1, (1.6935, 53.2)),
        (37.4086, 0.8222, None),
        (26.1684, 3.5, (1.84666, 23.78)),
        (151.1493, d9, None),
        (INF, d10, None),  # 10: stop
        (21.4719, 3.0, (1.76802, 49.24)),
        (-86.603, 1.0, (1.84666, 23.78)),
        (126.7776, 5.8273, None),
        (17.9813, 5.0, (1.497, 81.54)),
        (-19.2416, 0.2, None),  # 15
        (-156.68, 1.0, (1.8, 29.84)),
        (16.7907, 2.3, None),
        (31.1241, 2.0, (1.8061, 40.92)),
        (910.8764, d19, None),
        (63.7665, 1.0, (1.8061, 40.92)),  # 20
        (16.1697, 1.0, (1.67412, 20.1)),
        (25.673, d22, None),
        (INF, 4.2, (1.51633, 64.14)),
        (INF, 1.9845, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8446511B2/example-2")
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
