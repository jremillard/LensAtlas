"""US10095010B2/embodiment-8: zoom lens, 18 elements, 9.91 to 128.78 mm, f/2.85 to 4.6. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d9, d15, d16, d25, d28
    1: (9.91, 2.85, 33.05, 1.37, 4.46, 34.47, 11.29, 2.98, 17.18),
    2: (51.67, 4.1, 8.16, 24.01, 3.65, 12.64, 0.95, 14.38, 16.11),
    3: (128.78, 4.6, 3.29, 33.71, 4.64, 1.95, 0.95, 13.75, 16.75),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -4.52156e-05, 1.52174e-07, 1.30021e-09),
    11: (0.0, -7.82277e-05, 2.8531e-07, 7.8252e-10),
    17: (0.0, -9.01866e-06, -5.47165e-08, 3.07282e-10),
    18: (0.0, 2.16768e-05, -7.40304e-08, 4.56859e-10),
}  # fmt: skip


def rows(d7, d9, d15, d16, d25, d28):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (239.441, 1.73, (1.9165, 31.6)),  # 1
        (47.515, 6.63, (1.497, 81.5)),
        (-331.665, 0.15, None),
        (63.043, 3.3, (1.497, 81.5)),
        (1937.835, 0.13, None),  # 5
        (45.623, 3.48, (1.76385, 48.5)),
        (306.587, d7, None),
        (-144.621, 0.86, (1.83481, 42.7)),
        (13.998, d9, None),
        (-31.968, 0.95, (1.58313, 59.4)),  # 10
        (22.771, 2.94, None),
        (-20.484, 0.8, (1.43875, 94.9)),
        (-41.458, 0.11, None),
        (69.44, 1.69, (1.92286, 18.9)),
        (-77.197, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (18.267, 4.44, (1.58313, 59.4)),
        (-84.629, 3.85, None),
        (-196.103, 0.7, (1.834, 37.2)),
        (21.699, 0.45, None),  # 20
        (30.253, 3.54, (1.43875, 94.9)),
        (-25.349, 0.8, None),
        (19.304, 0.58, (1.95375, 32.3)),
        (13.881, 4.39, (1.48749, 70.2)),
        (-75.273, d25, None),  # 25
        (-124.442, 2.23, (1.84666, 23.8)),
        (-16.011, 0.58, (1.7859, 44.2)),
        (23.07, d28, None),
        (98.878, 5.07, (1.48749, 70.2)),
        (-16.186, 0.77, (2.00069, 25.5)),  # 30
        (-35.084, 0.17, None),
        (33.585, 4.49, (1.48749, 70.2)),
        (-35.391, 6.39, None),
        (INF, 1.6, (1.51633, 64.1)),
        (INF, 6.79, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10095010B2/embodiment-8")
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
    # From surface 33, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[32:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
