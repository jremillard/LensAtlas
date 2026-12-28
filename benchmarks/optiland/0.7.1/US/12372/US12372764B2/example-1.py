"""US12372764B2/example-1: zoom lens, 11 elements, 100.31 to 388 mm, f/5.77 to 8.24. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d5, d8, d13, d17, d20
    1: (100.31, 5.77, 12.17, 16.89, 41.71, 11.14, 18.95, 48.26),
    2: (200.0, 7.17, 6.17, 59.69, 26.23, 6.27, 11.89, 75.67),
    3: (388.0, 8.24, 3.19, 92.8, 3.6, 4.09, 2.07, 110.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    16: (0.0, -4.71184e-05, -1.69647e-07, 6.4716e-10, -6.68961e-12, 3.22858e-14),
    17: (0.0, -4.13756e-05, -1.60763e-07, 6.71955e-10, -4.98484e-12, 2.62649e-14),
}  # fmt: skip


def rows(d5, d8, d13, d17, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (103.753, 4.61, (1.48749, 70.2)),  # 1
        (INF, 0.15, None),
        (156.943, 1.9, (1.6134, 44.3)),
        (53.406, 5.96, (1.497, 81.5)),
        (380.919, d5, None),  # 5
        (-101.313, 1.0, (1.7725, 49.6)),
        (28.984, 2.85, (2.0509, 26.9)),
        (55.746, d8, None),
        (INF, 0.6, None),  # 9: stop
        (29.396, 5.49, (1.48749, 70.2)),  # 10
        (-59.441, 5.76, None),
        (-31.194, 1.3, (2.001, 29.1)),
        (-75.081, d13, None),
        (415.256, 3.5, (1.48749, 70.2)),
        (-30.719, 6.37, None),  # 15
        (49.641, 3.0, (1.5311, 55.9)),
        (47.793, d17, None),
        (-992.387, 2.22, (1.84666, 23.9)),
        (-42.688, 0.95, (1.804, 46.5)),
        (39.97, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12372764B2/example-1")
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
