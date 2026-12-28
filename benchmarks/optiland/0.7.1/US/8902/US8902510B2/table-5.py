"""US8902510B2/table-5: zoom lens, 9 elements, 5.14 to 14.91 mm, f/2.8 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d9, d17, d21
    1: (5.14, 2.8, 46.2, 21.697, 9.646, 0.531572),
    2: (10.0, 3.7, 25.5, 7.096, 15.449, 0.532004),
    3: (14.91, 4.5, 17.5, 2.015, 21.306, 0.532011),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -5.962e-05, -2.397e-07, -3.978e-09),
    11: (0.0, -5.955e-05, -8.318e-07, 0.0),
    12: (0.0, 3.204e-04, -5.79e-06, 1.556e-07),
    16: (0.0, 4.113e-04, -1.27e-05, 0.0),
    17: (0.0, 5.306e-04, 4.139e-06, 0.0),
}  # fmt: skip


def rows(d9, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (20.575, 1.637, (1.7725, 49.6)),  # 1
        (15.231, 0.2, (1.52972, 42.7)),
        (12.272, 1.887, None),
        (21.964, 1.2, (1.8042, 46.5)),
        (8.675, 3.45, None),  # 5
        (694.331, 1.2, (1.7725, 49.6)),
        (12.094, 2.516, None),
        (15.943, 2.621, (1.84666, 23.8)),
        (69.08, d9, None),
        (INF, 1.0, None),  # 10: stop
        (7.995, 4.961, (1.497, 81.6)),
        (-33.582, 0.257, None),
        (14.582, 2.184, (1.497, 81.6)),
        (-16.807, 2.02, (1.834, 37.3)),
        (10.52, 0.353, None),  # 15
        (15.493, 3.012, (1.55332, 71.7)),
        (-22.403, d17, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.62, None),
        (INF, 0.5, (1.51633, 64.1)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8902510B2/table-5")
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
