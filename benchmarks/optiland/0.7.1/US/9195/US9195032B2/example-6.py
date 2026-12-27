"""US9195032B2/example-6: zoom lens, 9 elements, 4.64 to 17.8 mm, f/2.05 to 4.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17, d19
    1: (4.64, 2.05, 41.775, 17.89, 3.99, 2.93, 1.79),
    2: (9.0, 3.22, None, 9.91, 2.4, 13.24, 1.05),
    3: (17.8, 4.86, None, 1.1, 4.21, 20.79, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.85058e-05, 4.76992e-07, -1.07358e-08, 4.32102e-11),
    2: (-0.452, -2.71303e-04, 2.00782e-08, -3.64745e-08, 0.0),
    8: (-0.324, -9.02599e-05, 7.82224e-07, 0.0, 0.0),
    9: (0.0, 2.39349e-04, -7.52152e-07, 1.06553e-08, 0.0),
    17: (0.0, -1.10231e-04, 1.86508e-06, -1.89133e-07, 0.0),
    19: (0.0, 1.70441e-03, -4.15019e-05, 5.05361e-07, 0.0),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (-38.01, 0.7, (1.7432, 49.34)),  # 1
        (7.423, 2.39, None),
        (INF, 9.8, (1.83481, 42.71)),
        (INF, 0.2, None),
        (22.864, 1.41, (1.92286, 18.9)),  # 5
        (44.118, d6, None),
        (INF, 1.1, None),  # 7: stop
        (9.115, 2.45, (1.58313, 59.38)),
        (-25.067, 0.2, None),
        (9.466, 1.63, (1.51633, 64.14)),  # 10
        (11.964, 0.5, (1.84666, 23.78)),
        (6.71, 1.22, None),
        (237.08, 0.5, (1.69895, 30.13)),
        (14.487, 1.68, (1.58313, 59.38)),
        (-13.429, d15, None),  # 15
        (25.892, 0.7, (1.51633, 64.14)),
        (6.706, d17, None),
        (28.059, 2.25, (1.58313, 59.38)),
        (-9.015, d19, None),
        (INF, 0.3, (1.51633, 64.14)),  # 20
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9195032B2/example-6")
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
