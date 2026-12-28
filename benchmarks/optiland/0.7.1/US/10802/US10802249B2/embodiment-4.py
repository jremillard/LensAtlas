"""US10802249B2/embodiment-4: zoom lens, 12 elements, 24.71 to 67.99 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d2, d8, d13, d15, d18, d20, d24
    1: (24.71, 4.12, 41.2, 0.7, 22.25, 2.21, 3.49, 2.79, 8.94, 13.5),
    2: (39.93, 4.12, 28.45, 11.37, 10.04, 3.31, 2.39, 2.63, 9.11, 24.36),
    3: (67.99, 4.12, 17.65, 24.73, 2.0, 4.7, 0.99, 1.19, 10.54, 42.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -1.7705e-05, -5.02997e-08, -1.31982e-10, 1.06691e-12),
    11: (0.0, 3.89789e-05, -1.60822e-07, 9.59375e-10, -1.43458e-12),
    15: (0.0, 2.59262e-05, 1.67826e-07, -2.21218e-09, 1.30691e-11),
    21: (0.0, -1.92701e-06, -3.02604e-08, 1.45772e-09, -1.35008e-11),
    22: (0.0, -1.40335e-05, 7.31668e-08, -4.67991e-10, 5.37322e-13),
}  # fmt: skip


def rows(d2, d8, d13, d15, d18, d20, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (60.263, 4.64, (1.72916, 54.7)),  # 1
        (266.824, d2, None),
        (67.746, 1.2, (1.90043, 37.4)),
        (15.564, 9.86, None),
        (-100.786, 0.9, (1.497, 81.5)),  # 5
        (32.647, 0.2, None),
        (27.975, 3.07, (2.00069, 25.5)),
        (75.823, d8, None),
        (INF, 0.3, None),  # 9: stop
        (15.41, 6.38, (1.59201, 67)),  # 10
        (-41.457, 0.97, None),
        (865.224, 0.8, (1.6779, 55.3)),
        (14.638, d13, None),
        (22.989, 4.35, (1.4971, 81.6)),
        (-30.671, d15, None),  # 15
        (-69.681, 4.43, (1.59522, 67.7)),
        (-12.298, 0.8, (1.85478, 24.8)),
        (-19.189, d18, None),
        (52.703, 0.7, (2.001, 29.1)),
        (19.139, d20, None),  # 20
        (-16.412, 1.4, (1.4971, 81.6)),
        (-134.38, 0.15, None),
        (-1034.372, 5.34, (2.00069, 25.5)),
        (-35.027, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10802249B2/embodiment-4")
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
