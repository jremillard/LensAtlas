"""US8514497B2/example-4: zoom lens, 6 elements, 4.63 to 17.87 mm, f/2.86 to 5.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11, d13
    1: (4.63, 2.86, 39.93, 11.9, 4.33, 2.71, 1.01046),
    2: (11.34, 4.43, 18.87, 2.68, 11.1, 2.98, 1.022113),
    3: (17.87, 5.96, 12.23, 0.35, 17.86, 3.25, 1.059561),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.01391, 6.34824e-04, 9.99188e-06, -3.14694e-07, 1.08762e-08),
    5: (-0.843192, 1.12661e-03, 4.84084e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (60.111, 1.05, (1.91082, 35.3)),  # 1: stop
        (4.938, 1.4, None),
        (7.301, 1.44, (2.10225, 16.8)),
        (11.655, d4, None),
        (3.781, 1.75, (1.85135, 40.1)),  # 5
        (11.461, 0.5, (1.92286, 20.9)),
        (3.303, 0.65, None),
        (9.556, 1.02, (1.7725, 49.6)),
        (-16.295, d9, None),
        (24.649, 1.34, (1.60311, 60.6)),  # 10
        (-35.341, d11, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, d13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8514497B2/example-4")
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
