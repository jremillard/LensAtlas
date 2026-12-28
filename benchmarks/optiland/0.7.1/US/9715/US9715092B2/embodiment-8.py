"""US9715092B2/embodiment-8: zoom lens, 11 elements, 1.67 to 8.32 mm, f/1.6 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d9, d17, d19
    1: (1.67, 1.6, None, 0.5, 25.26, 1.5, 1.66),
    2: (2.76, 1.86, None, 0.56, 13.04, 3.63, 2.76),
    3: (8.32, 3.5, 27.71, 0.62, 1.5, 7.59, 15.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.235887, -7.55418e-05, -3.32982e-07, 8.59163e-09, -1.45109e-10),
    12: (0.0, 1.12583e-04, -6.22943e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d9, d17, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (28.936, 1.1, (1.788, 47.4)),  # 1
        (11.68, 4.46, None),
        (34.847, 0.75, (1.788, 47.4)),
        (7.299, 8.22, None),
        (-21.543, 0.45, (1.755, 52.3)),  # 5
        (28.56, d6, None),
        (27.485, 0.45, (1.497, 81.5)),
        (14.534, 1.6, (1.95906, 17.5)),
        (49.301, d9, None),
        (INF, 1.0, None),  # 10: stop
        (12.493, 6.0, (1.6935, 53.2)),
        (-40.391, 2.3, None),
        (39.19, 0.4, (1.84666, 23.8)),
        (9.077, 2.96, (1.497, 81.5)),
        (-14.975, 0.15, None),  # 15
        (440.811, 1.05, (1.497, 81.5)),
        (-32.689, d17, None),
        (-29.587, 0.7, (1.7725, 49.6)),
        (-305.083, d19, None),
        (14.495, 2.09, (1.497, 81.5)),  # 20
        (-38.318, 2.0, None),
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 1.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9715092B2/embodiment-8")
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
