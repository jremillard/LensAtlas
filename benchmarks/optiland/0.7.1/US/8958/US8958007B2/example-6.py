"""US8958007B2/example-6: zoom lens, 9 elements, 18.5 to 50 mm, f/3.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d19
    1: (18.5, 3.6, 36.44, 38.6, 35.41),
    2: (31.1, 4.46, 23.71, 14.11, 47.57),
    3: (50.0, 5.8, 15.28, 0.52, 65.82),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -5.13651e-06, -4.27025e-08, 1.32976e-10, -6.45914e-13),
}  # fmt: skip


def rows(d6, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (40.673, 1.5, (1.7725, 49.6)),  # 1
        (18.946, 5.07, None),
        (55.594, 1.2, (1.804, 46.6)),
        (19.022, 5.6, None),
        (23.964, 3.2, (1.78472, 25.7)),  # 5
        (47.434, d6, None),
        (40.959, 2.0, (1.51633, 64.1)),
        (-201.861, 4.45, None),
        (-28.676, 0.9, (1.7725, 49.6)),
        (-85.337, 1.54, None),  # 10
        (32.423, 3.0, (1.6779, 55.3)),
        (-46.634, 1.04, None),
        (INF, 0.98, None),  # 13: stop
        (21.471, 2.5, (1.60311, 60.6)),
        (977.344, 0.91, None),  # 15
        (-44.615, 3.66, (1.738, 32.3)),
        (16.43, 2.56, None),
        (70.329, 2.5, (1.51742, 52.4)),
        (-24.874, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8958007B2/example-6")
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
