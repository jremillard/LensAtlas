"""US9939620B2/data-3: zoom lens, 13 elements, 4 to 155.31 mm, f/1.65 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d21, d24
    1: (4.0, 1.65, 36.85, 0.58, 37.05, 4.64, 8.75),
    2: (9.71, 1.92, 17.17, 11.37, 19.6, 6.85, 13.2),
    3: (42.23, 2.74, 4.06, 23.87, 6.09, 3.19, 17.87),
    4: (155.31, 4.9, 1.11, 28.98, 1.8, 18.19, 2.05),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.267885, -2.16198e-05, -1.62899e-08, -1.14778e-09),
    17: (-1.91247, 4.91855e-05, -2.11045e-07, 0.0),
    22: (-1.52968, 1.83889e-05, -1.3795e-07, 0.0),
}  # fmt: skip


def rows(d7, d14, d21, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (61.694, 1.25, (1.85478, 24.8)),  # 1
        (36.692, 5.09, (1.497, 81.5)),
        (351.098, 0.15, None),
        (37.818, 3.63, (1.59522, 67.7)),
        (144.011, 0.1, None),  # 5
        (32.749, 2.61, (1.59522, 67.7)),
        (70.333, d7, None),
        (113.068, 0.45, (2.001, 29.1)),
        (7.545, 3.71, None),
        (-33.501, 0.4, (1.91082, 35.3)),  # 10
        (23.071, 0.12, None),
        (14.104, 3.4, (1.95906, 17.5)),
        (-19.233, 0.4, (2.001, 29.1)),
        (59.892, d14, None),
        (INF, 0.34, None),  # 15: stop
        (12.356, 3.24, (1.58313, 59.4)),
        (-43.588, 6.06, None),
        (-33.488, 0.45, (2.001, 29.1)),
        (16.641, 1.98, None),
        (41.86, 2.22, (1.48749, 70.2)),  # 20
        (-14.224, d21, None),
        (15.458, 2.66, (1.55332, 71.7)),
        (-20.46, 0.5, (1.85478, 24.8)),
        (-28.023, d24, None),
        (INF, 1.44, (1.51633, 64.1)),  # 25
        (INF, 3.81, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9939620B2/data-3")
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
