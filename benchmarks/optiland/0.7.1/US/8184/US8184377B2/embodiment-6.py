"""US8184377B2/embodiment-6: zoom lens, 12 elements, 5.5 to 108.8 mm, f/2.87 to 5.21. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d13, d20, d22, d24
    1: (5.5, 2.87, 36.0, 0.7, 33.27, 9.9, 1.7, 8.77, 7.26),
    2: (9.8, 3.44, None, 5.5, 20.21, 5.86, 6.17, 8.18, 7.85),
    3: (24.5, 4.01, None, 22.5, 10.24, 3.58, 11.66, 4.96, 11.07),
    4: (108.8, 5.21, None, 41.0, 2.6, 1.35, 14.98, 11.18, 4.85),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.67, -1.05133e-04, -6.34101e-07, -1.04927e-08),
    15: (-10.0023, 5.28572e-05, 0.0, 0.0),
    25: (-11060.5, -3.0101e-04, 5.4435e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d13, d20, d22, d24):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (114.98, 1.2, (1.90366, 31.3)),  # 1
        (42.641, 0.15, None),
        (43.124, 3.37, (1.59282, 68.6)),
        (-192.018, 0.16, None),
        (35.49, 2.61, (1.60311, 60.6)),  # 5
        (149.203, d6, None),
        (213.504, 0.75, (1.883, 40.8)),
        (8.812, 4.04, None),
        (-21.897, 0.65, (1.713, 53.9)),
        (49.832, 0.15, None),  # 10
        (19.595, 1.8, (1.94595, 18)),
        (154.459, d12, None),
        (INF, d13, None),  # 13: stop
        (11.364, 2.98, (1.58313, 59.4)),
        (-108.28, 3.6, None),  # 15
        (25.65, 0.6, (1.84666, 23.9)),
        (10.138, 0.49, None),
        (15.249, 2.07, (1.48749, 70.2)),
        (-27.912, 0.3, None),
        (INF, d20, None),  # 20
        (165.797, 0.6, (1.48749, 70.2)),
        (17.437, d22, None),
        (13.492, 1.85, (1.48749, 70.2)),
        (-193.547, d24, None),
        (-75.848, 0.75, (1.55332, 71.7)),  # 25
        (55.219, 1.0, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8184377B2/embodiment-6")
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
