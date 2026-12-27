"""US12399352B2/example-4: zoom lens, 14 elements, 19.72 to 53.16 mm, f/4.12 to 6.07. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d2, d11, d17, d20, d22, d24, d26
    1: (19.72, 4.12, 48.13, 0.67, 24.1, 8.62, 4.53, 5.56, 1.37, 21.4),
    2: (32.07, 5.08, None, 9.96, 10.74, 5.36, 6.06, 7.29, 7.55, 30.38),
    3: (53.16, 6.07, None, 25.28, 0.8, 1.83, 6.02, 10.86, 5.19, 51.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.78711e-06, 1.18552e-08, 0.0, 0.0),
    23: (0.0, -6.82095e-05, 2.64141e-07, -1.97264e-09, 5.95498e-12),
    24: (0.0, -5.99353e-05, 2.04911e-07, -1.2064e-09, 2.99152e-12),
}  # fmt: skip


def rows(d2, d11, d17, d20, d22, d24, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (57.509, 5.16, (1.60311, 60.6)),  # 1
        (205.096, d2, None),
        (86.022, 1.5, (1.8515, 40.8)),
        (21.448, 2.69, None),
        (38.852, 0.15, (1.56039, 36.6)),  # 5
        (40.313, 1.3, (1.7725, 49.6)),
        (14.601, 7.04, None),
        (-57.247, 1.2, (1.497, 81.6)),
        (24.306, 0.35, None),
        (23.136, 4.33, (1.91082, 35.3)),  # 10
        (310.933, d11, None),
        (75.644, 3.09, (1.59282, 68.6)),
        (-94.391, 3.05, None),
        (INF, 2.93, None),  # 14: stop
        (73.587, 7.1, (1.55032, 75.5)),  # 15
        (-13.553, 1.3, (1.8042, 46.5)),
        (-26.222, d17, None),
        (62.686, 1.5, (1.8707, 40.7)),
        (17.806, 8.9, (1.5941, 60.5)),
        (-37.108, d20, None),  # 20
        (349.61, 1.2, (1.8707, 40.7)),
        (32.301, d22, None),
        (-797.162, 2.5, (1.5311, 55.9)),
        (910.78, d24, None),
        (1862.912, 5.35, (1.51742, 52.2)),  # 25
        (-36.134, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12399352B2/example-4")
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
