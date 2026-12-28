"""US8902510B2/table-29: zoom lens, 9 elements, 5.14 to 14.86 mm, f/2.8 to 4.5. Optiland 0.7.1.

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
    1: (5.14, 2.8, 46.0, 22.178, 7.461, 0.529372),
    2: (10.01, 3.7, 25.4, 6.634, 12.94, 0.5288),
    3: (14.86, 4.5, 17.5, 1.277, 18.4, 0.527103),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -7.795e-05, -1.683e-07, -4.214e-09),
    11: (0.0, -7.397e-05, -3.595e-07, 0.0),
    12: (0.0, 3.652e-04, -5.995e-06, 2.598e-07),
    16: (0.0, 5.956e-04, -1.834e-05, 0.0),
    17: (0.0, 6.814e-04, 1.502e-06, 0.0),
}  # fmt: skip


def rows(d9, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (25.697, 1.637, (1.7725, 49.6)),  # 1
        (14.523, 0.2, (1.52972, 42.7)),
        (12.085, 0.48, None),
        (14.171, 1.2, (1.8042, 46.5)),
        (8.837, 3.906, None),  # 5
        (-291.177, 1.2, (1.7725, 49.6)),
        (12.932, 3.973, None),
        (19.885, 2.37, (1.84666, 23.8)),
        (76.387, d9, None),
        (INF, 1.0, None),  # 10: stop
        (7.72, 5.675, (1.497, 81.6)),
        (-35.514, 0.286, None),
        (13.352, 2.597, (1.497, 81.6)),
        (-14.63, 2.02, (1.834, 37.3)),
        (9.41, 0.413, None),  # 15
        (15.972, 1.856, (1.55332, 71.7)),
        (-20.979, d17, None),
        (INF, 0.55, (1.51633, 64.1)),
        (INF, 2.02, None),
        (INF, 0.5, (1.51633, 64.1)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8902510B2/table-29")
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
