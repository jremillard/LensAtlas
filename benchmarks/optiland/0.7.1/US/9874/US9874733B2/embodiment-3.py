"""US9874733B2/embodiment-3: zoom lens, 12 elements, 18.61 to 53.35 mm, f/3.56 to 5.87. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d6, d16, d19, d23
    1: (18.61, 3.56, 36.28, 37.19, 2.6, 8.93, 35.08),
    2: (34.0, 4.54, 21.89, 11.56, 6.71, 4.82, 50.06),
    3: (53.35, 5.87, 14.36, 1.0, 10.08, 1.45, 69.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (3.13499, -1.47012e-05, 5.83858e-07, -6.3128e-09, 2.60524e-11, -3.2373e-14),
    4: (0.320136, -9.21092e-05, 2.17424e-06, -3.05025e-08, 1.73686e-10, -3.75407e-13),
    5: (0.0, -6.33227e-05, 1.80297e-06, -2.55764e-08, 1.59451e-10, -3.46621e-13),
    6: (0.0, -3.23085e-05, 6.31488e-07, -1.01132e-08, 7.11828e-11, -1.57187e-13),
    21: (0.0, 2.78895e-05, 6.71425e-08, -8.06438e-10, 1.19632e-11, -4.70458e-14),
}  # fmt: skip


def rows(d6, d16, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (77.227, 1.2, (1.60311, 60.6)),  # 1
        (14.538, 7.67, None),
        (57.781, 1.8, (1.52996, 55.8)),
        (19.165, 1.23, None),
        (24.881, 3.54, (1.607, 27)),  # 5
        (79.949, d6, None),
        (37.457, 2.4, (1.48749, 70.2)),
        (-58.433, 4.39, None),
        (-31.212, 0.6, (1.65844, 50.9)),
        (82.442, 2.59, None),  # 10
        (39.725, 3.09, (1.62523, 36.6)),
        (-32.748, 0.15, None),
        (33.079, 3.52, (1.48749, 70.2)),
        (-25.332, 0.6, (1.84666, 23.8)),
        (-139.681, 1.0, None),  # 15
        (INF, d16, None),  # 16: stop
        (-95.354, 0.6, (1.6398, 34.5)),
        (11.175, 3.12, (1.68498, 31.4)),
        (49.778, d19, None),
        (211.111, 1.7, (1.52996, 55.8)),  # 20
        (202.405, 0.52, None),
        (-350.662, 2.11, (1.51633, 64.1)),
        (-32.135, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9874733B2/embodiment-3")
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
