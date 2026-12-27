"""US8004585B2/embodiment-18: zoom lens, 13 elements, 12.25 to 58.496 mm, f/3.52 to 5.79. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d17, d24
    1: (12.2497, 3.52073, 43.8136, 0.8, 15.75, 2.3871, 3.8361, 14.251994),
    2: (26.7697, 4.69668, None, 13.856, 6.638, 3.7055, 1.7097, 24.42028),
    3: (58.4965, 5.7891, None, 28.61, 1.5347, 4.0618, 1.1283, 35.648997),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (0.0, 4.0844e-05, 1.16725e-06, 1.00452e-08, 0.0, 0.0),
    13: (0.0, 6.23327e-05, 8.72583e-07, 1.27905e-08, 0.0, 0.0),
    15: (0.00749904, 2.87864e-07, -7.57882e-07, 1.85991e-08, -5.34654e-10, 0.0),
    20: (0.0, -1.32368e-04, -1.96725e-06, 1.78704e-08, -3.79119e-12, -1.04689e-11),
}  # fmt: skip


def rows(d5, d11, d13, d17, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (55.8449, 1.2, (1.84666, 23.8)),  # 1
        (36.5199, 3.6476, (1.62299, 58.1)),
        (79.0043, 0.1, None),
        (41.5211, 3.7275, (1.72916, 54.7)),
        (127.0006, d5, None),  # 5
        (47.4868, 0.7, (1.883, 40.8)),
        (9.2129, 5.1979, None),
        (-36.3151, 0.7, (1.713, 53.9)),
        (22.5495, 0.6602, None),
        (17.6537, 2.1366, (1.92286, 20.9)),  # 10
        (70.5091, d11, None),
        (49.2019, 1.5759, (1.62299, 58.1)),
        (-25.6617, d13, None),
        (INF, 0.8, None),  # 14: stop
        (8.9895, 3.7358, (1.60602, 57.4)),  # 15
        (-23.0464, 0.6011, (1.80611, 40.7)),
        (10.7968, d17, None),
        (15.2392, 2.9598, (1.5168, 64.2)),
        (-16.5307, 0.4745, None),
        (-319.441, 1.1, (1.84666, 23.8)),  # 20
        (14.2931, 2.6353, None),
        (20.4679, 3.8261, (1.6727, 32.2)),
        (-17.4461, 0.7, (1.8042, 46.5)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004585B2/embodiment-18")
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
