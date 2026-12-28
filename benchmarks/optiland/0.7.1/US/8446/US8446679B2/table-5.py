"""US8446679B2/table-5: zoom lens, 8 elements, 18.6 to 53 mm, f/3.6 to 6.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d16, d18
    1: (18.6, 3.6, 43.0, 16.07, 5.746, 2.178, 4.002218),
    2: (28.01, 4.8, 28.3, 9.971, 3.401, 11.96, 4.003028),
    3: (53.0, 6.7, 15.1, 2.0, 1.394, 33.728, 4.009106),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -1.929e-04, -9.473e-07, 0.0),
    10: (0.0, 1.392e-05, -3.276e-07, 0.0),
    11: (0.0, 2.739e-05, 1.642e-07, 0.0),
    13: (0.0, 4.397e-05, 1.392e-06, 6.448e-09),
    14: (0.0, -2.479e-05, 7.396e-07, 1.127e-08),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (-617.73, 1.2, (1.618, 63.4)),  # 1
        (13.287, 3.3, None),
        (16.041, 2.2, (1.84666, 23.8)),
        (23.384, d4, None),
        (INF, 1.0, None),  # 5: stop
        (13.168, 4.6, (1.497, 81.6)),
        (-13.157, 1.1, (1.90366, 31.3)),
        (-42.053, 1.771, None),
        (-113.546, 4.46, (1.59201, 67)),
        (-12.046, d10, None),  # 10
        (176.416, 1.5, (1.52538, 56.3)),
        (20.741, 1.61, None),
        (-79.945, 2.36, (1.60641, 27.2)),
        (-29.955, 3.83, None),
        (-8.993, 1.2, (1.58913, 61.2)),  # 15
        (-21.985, d16, None),
        (INF, 2.0, (1.51633, 64.1)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8446679B2/table-5")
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
