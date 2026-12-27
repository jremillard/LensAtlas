"""US10908400B2/example-11: zoom lens, 9 elements, 2.32 to 11.2 mm, f/1.44 to 2.39. Optiland 0.7.1.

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
    1: (2.32, 1.44, 39.7, 0.94, 9.58, 5.4, 1.6),
    2: (6.82, 1.91, None, 7.94, 2.58, 3.35, 3.65),
    3: (11.2, 2.39, None, 9.28, 1.24, 1.3, 5.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -9.20439e-04, -1.83244e-05, 1.20367e-06, -1.2865e-07, 2.418e-09),
    12: (0.0, 8.51021e-04, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (18.105, 3.7, (1.7725, 49.6)),  # 1
        (-65.729, 0.7, (1.95906, 17.5)),
        (336.527, d3, None),
        (-171.93, 0.4, (1.95375, 32.3)),
        (4.408, 2.19, None),  # 5
        (-8.233, 0.35, (1.91082, 35.3)),
        (60.415, 0.43, None),
        (21.515, 1.29, (1.95906, 17.5)),
        (-17.462, d9, None),
        (INF, d10, None),  # 10: stop
        (4.979, 3.01, (1.55332, 71.7)),
        (-12.434, 0.15, None),
        (4.832, 1.75, (1.497, 81.5)),
        (25.948, 0.35, (2.001, 29.1)),
        (3.451, 0.65, None),  # 15
        (5.575, 1.6, (1.497, 81.5)),
        (-10.43, d17, None),
        (INF, 1.1, (1.51633, 64.1)),
        (INF, 1.81, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10908400B2/example-11")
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
