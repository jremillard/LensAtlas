"""US8958007B2/example-2: zoom lens, 10 elements, 18.5 to 54 mm, f/3.49 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d8, d10, d12, d21
    1: (18.5, 3.49, 36.44, 36.82, 2.49, 1.65, 37.98),
    2: (32.89, 4.39, 22.55, 12.58, 2.93, 1.21, 52.51),
    3: (54.0, 5.8, 14.2, 0.95, 3.6, 0.54, 74.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, -3.67398e-05, -1.79951e-08, -2.58363e-09, 2.55887e-11),
}  # fmt: skip


def rows(d8, d10, d12, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (234.122, 3.3, (1.51633, 64.1)),  # 1
        (-369.717, 0.5, None),
        (38.841, 1.5, (1.713, 53.9)),
        (18.094, 7.04, None),
        (174.872, 1.2, (1.7725, 49.6)),  # 5
        (21.288, 4.85, None),
        (24.017, 3.2, (1.76182, 26.5)),
        (47.796, d8, None),
        (56.124, 2.0, (1.51633, 64.1)),
        (-696.875, d10, None),  # 10
        (-33.197, 0.9, (1.7725, 49.6)),
        (-249.811, d12, None),
        (25.574, 2.8, (1.60311, 60.6)),
        (-58.349, 1.04, None),
        (INF, 0.99, None),  # 15: stop
        (17.607, 2.5, (1.60311, 60.6)),
        (55.288, 2.76, None),
        (-100.236, 0.7, (1.738, 32.3)),
        (18.766, 3.06, None),
        (47.624, 2.5, (1.58313, 59.4)),  # 20
        (-38.69, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8958007B2/example-2")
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
