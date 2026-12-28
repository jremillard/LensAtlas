"""US7885013B2/example-5: zoom lens, 9 elements, 5.12 to 48.96 mm, f/3.3 to 6.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16
    1: (5.12, 3.3, 40.26, 0.22, 15.5, 3.49, 3.94),
    2: (8.76, 4.23, 23.7, 3.62, 11.82, 8.39, 3.4),
    3: (15.93, 5.0, 13.365, 8.54, 8.18, 12.35, 3.71),
    4: (28.29, 5.62, 7.675, 13.19, 5.41, 15.18, 3.4),
    5: (48.96, 6.01, 4.51, 16.42, 1.39, 16.8, 3.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.85007e-06, 6.48772e-10, -1.78686e-10, 9.92964e-13),
    4: (9.661, 3.86707e-05, -9.71266e-07, 4.00322e-08, -4.59818e-10),
    5: (0.487, 3.15015e-05, 6.2189e-06, -5.15861e-07, 1.52931e-08),
    8: (-1.686, -3.65583e-04, -2.14376e-06, 9.39262e-08, -8.53029e-09),
    10: (1.266, -1.65072e-03, -5.88005e-05, -5.46088e-06, -2.59951e-07),
    11: (-6.076, 1.19118e-04, 4.57799e-06, -7.41918e-06, 5.32189e-07),
    15: (0.0, 7.57492e-05, -5.18922e-07, 0.0, 0.0),
    16: (0.0, 1.02405e-04, -1.89883e-06, 2.69622e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (26.484, 0.8, (1.94595, 17.98)),  # 1
        (19.039, 3.57, (1.76802, 49.24)),
        (-142.037, d3, None),
        (-83.779, 0.8, (1.85135, 40.1)),
        (7.043, 2.45, None),  # 5
        (-209.901, 1.82, (1.94595, 17.98)),
        (-14.409, 0.7, (1.76802, 49.24)),
        (59.068, d8, None),
        (INF, 0.3, None),  # 9: stop
        (5.492, 2.38, (1.6935, 53.21)),  # 10
        (-18.302, 0.1, None),
        (5.217, 1.46, (1.497, 81.54)),
        (34.074, 0.51, (2.0033, 28.27)),
        (3.421, d14, None),
        (25.754, 2.63, (1.76802, 49.24)),  # 15
        (-16.836, d16, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7885013B2/example-5")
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
