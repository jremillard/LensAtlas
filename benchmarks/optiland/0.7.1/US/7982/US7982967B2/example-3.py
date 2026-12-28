"""US7982967B2/example-3: zoom lens, 11 elements, 5.15 to 25.96 mm, f/2.77 to 3.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d19, d21, d23, d25
    1: (5.15, 2.77, 34.1, 0.7, 27.77, 8.8, 6.75, 2.81, 4.79, 1.004656),
    2: (13.06, 4.01, 16.53, 11.3, 14.47, 1.97, 6.61, 4.92, 11.87, 1.010587),
    3: (100.0, 6.0, 2.22, 44.83, 2.49, 1.5, 14.52, 15.18, 7.28, 0.994163),
    4: (6.69, 3.2, 30.09, 2.28, 24.09, 4.95, 7.12, 3.83, 5.68, 0.988861),
    5: (25.96, 3.96, 8.49, 26.44, 5.07, 6.15, 6.11, 8.29, 15.8, 0.989945),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-1.707, 1.5474e-04, -2.14388e-07, 7.69038e-09),
    14: (-10.9201, 6.10142e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (114.094, 1.3, (1.8061, 33.3)),  # 1
        (40.231, 3.6, (1.497, 81.5)),
        (-295.208, 0.2, None),
        (41.905, 2.6, (1.63854, 55.4)),
        (465.512, d5, None),  # 5
        (215.06, 1.0, (1.883, 40.8)),
        (7.924, 3.6, None),
        (-23.615, 0.7, (1.83481, 42.7)),
        (53.407, 0.2, None),
        (18.326, 2.0, (1.94595, 18)),  # 10
        (395.445, d11, None),
        (INF, d12, None),  # 12: stop
        (9.181, 3.0, (1.58313, 59.4)),
        (-123.511, 2.16, None),
        (22.719, 0.7, (1.84666, 23.9)),  # 15
        (9.079, 0.8, None),
        (27.197, 2.0, (1.48749, 70.2)),
        (-16.622, 0.3, None),
        (INF, d19, None),
        (-33.467, 1.0, (1.48749, 70.2)),  # 20
        (86.922, d21, None),
        (17.364, 2.0, (1.48749, 70.2)),
        (508.631, d23, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7982967B2/example-3")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
