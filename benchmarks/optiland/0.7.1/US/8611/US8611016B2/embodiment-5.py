"""US8611016B2/embodiment-5: zoom lens, 16 elements, 46.35 to 164.901 mm, f/4.12 to 5.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d8, d10, d19, d26, d28
    1: (46.3504, 4.12011, 13.4481, 1.0, 5.4738, 28.6522, 8.2124, 9.4521, 17.091996),
    2: (82.4158, 5.25328, None, 15.3477, 5.1228, 14.6555, 9.5058, 8.1587, 17.091503),
    3: (164.9008, 5.76839, None, 30.7796, 3.3464, 1.0, 3.2294, 14.4352, 17.089506),
}

ASPHERES = {  # surface: K, A4, A6
    11: (0.0, -9.65644e-06, -8.2071e-09),
    12: (0.0, 3.90372e-06, 1.18015e-08),
    17: (0.0, -2.08147e-05, 2.47893e-10),
}  # fmt: skip


def rows(d5, d8, d10, d19, d26, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (65.2156, 1.0, (1.80518, 25.5)),  # 1
        (41.849, 4.8422, (1.497, 81.6)),
        (-451.3491, 0.15, None),
        (57.8536, 3.2484, (1.48749, 70.4)),
        (-1298.8882, d5, None),  # 5
        (481.122, 0.9, (1.8061, 33.3)),
        (15.6056, 2.186, (1.94595, 18)),
        (29.5361, d8, None),
        (-32.9128, 0.7, (1.62041, 60.3)),
        (255.1391, d10, None),  # 10
        (18.9846, 4.022, (1.7143, 38.9)),
        (-263.2516, 1.5, None),
        (INF, 1.5274, None),  # 13: stop
        (107.1448, 0.8, (1.90366, 31.3)),
        (13.4281, 3.8488, (1.497, 81.6)),  # 15
        (292.3383, 6.9607, None),
        (23.3907, 3.8437, (1.5067, 70.5)),
        (-26.0011, 0.8, (1.80518, 25.5)),
        (-34.2835, d19, None),
        (20.5716, 0.6, (1.83481, 42.7)),  # 20
        (13.0579, 3.1108, None),
        (-28.4036, 0.6, (1.7725, 49.6)),
        (26.0589, 2.9432, (1.76182, 26.6)),
        (-32.8083, 0.15, None),
        (50.2477, 0.7685, (1.7725, 49.6)),  # 25
        (18.1686, d26, None),
        (17.31, 3.1831, (1.5168, 64.2)),
        (28.2837, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8611016B2/embodiment-5")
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
