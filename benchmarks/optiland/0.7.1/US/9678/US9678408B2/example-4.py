"""US9678408B2/example-4: zoom lens, 12 elements, 15.62 to 42.97 mm, f/2.5 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d7, d12, d15, d18, d20, d22
    1: (15.62, 2.5, 35.65, 24.56, 0.09, 1.52, 0.28, 1.95, 3.18, 13.14),
    2: (29.46, 2.88, 24.22, 2.6, 4.8, 1.28, 2.49, 4.51, 5.32, 17.03),
    3: (42.97, 2.88, 17.63, 0.95, 0.09, 0.39, 7.44, 6.32, 2.97, 20.07),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -9.74919e-06, -6.24164e-09, 2.0832e-10, -3.58322e-13),
    3: (0.0, 2.63433e-06, -5.70372e-08, 3.17559e-10, -2.4669e-12),
    8: (0.0, -6.73244e-07, 5.48987e-09, -1.15789e-10, 2.43864e-13),
    18: (0.0, 6.56717e-05, -1.90965e-07, -5.11771e-11, 0.0),
}  # fmt: skip


def rows(d6, d7, d12, d15, d18, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (71.757, 1.73, (1.72593, 54)),  # 1
        (16.634, 4.36, None),
        (-845.569, 0.99, (1.85135, 40.1)),
        (41.806, 0.39, None),
        (38.97, 1.48, (1.94595, 18)),  # 5
        (91.513, d6, None),
        (INF, d7, None),  # 7: stop
        (22.484, 2.42, (1.83635, 40.4)),
        (70.946, 1.28, None),
        (28.848, 3.39, (1.83556, 42.7)),  # 10
        (-69.857, 1.4, (1.85478, 24.8)),
        (53.498, d12, None),
        (20.045, 0.69, (1.83862, 35.3)),
        (9.968, 7.17, (1.61385, 60.6)),
        (-50.851, d15, None),  # 15
        (-44.516, 2.49, (1.728, 28.5)),
        (-8.679, 0.59, (1.79389, 30.4)),
        (25.617, d18, None),
        (41.856, 3.72, (1.83662, 42.9)),
        (-31.671, d20, None),  # 20
        (-49.442, 0.68, (1.497, 81.5)),
        (44.324, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9678408B2/example-4")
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
