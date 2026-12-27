"""US10908400B2/example-3: zoom lens, 9 elements, 2.23 to 11.75 mm, f/1.44 to 2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d17
    1: (2.23, 1.44, 40.5, 0.83, 11.25, 4.81, 1.75),
    2: (6.77, 1.93, None, 8.85, 3.22, 3.04, 3.52),
    3: (11.75, 2.41, None, 10.83, 1.25, 1.27, 5.29),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -1.24402e-03, -4.03182e-05, 8.84866e-07, -1.32893e-07, -4.32778e-09),
    12: (0.0, 8.10344e-04, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (19.812, 3.73, (1.804, 46.6)),  # 1
        (-80.555, 0.7, (1.95906, 17.5)),
        (229.704, d3, None),
        (312.257, 0.4, (2.001, 29.1)),
        (4.518, 2.38, None),  # 5
        (-8.438, 0.35, (1.91082, 35.3)),
        (72.812, 0.41, None),
        (23.29, 1.37, (1.95906, 17.5)),
        (-15.438, d9, None),
        (INF, d10, None),  # 10: stop
        (4.313, 2.5, (1.58313, 59.4)),
        (-15.592, 0.15, None),
        (5.073, 1.51, (1.48749, 70.2)),
        (29.323, 0.35, (2.00069, 25.5)),
        (3.164, 0.37, None),  # 15
        (5.801, 1.25, (1.60311, 60.6)),
        (-16.218, d17, None),
        (INF, 1.1, (1.51633, 64.1)),
        (INF, 1.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10908400B2/example-3")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
