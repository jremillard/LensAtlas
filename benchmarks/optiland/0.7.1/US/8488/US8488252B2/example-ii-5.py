"""Zoom lens, 8 elements, 5.1502 to 24.2468 mm, f/3.36799 to 6.08586. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8

POSITIONS = {  # entrance pupil diameter, d3, d7, d13, d15, d17
    1: (1.52916, 0.5, 14.3915, 1.908, 5.8392, 0.522839),
    2: (2.64802, 6.7039, 5.534, 5.932, 6.0058, 0.482901),
    3: (3.98412, 12.2752, 1.45, 15.4461, 2.4937, 0.493235),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.24803e-05, 9.08317e-08, -2.33945e-09, 1.85152e-11),
    4: (0.0, 0.000277065, -3.77369e-06, 2.47575e-08, -8.2856e-11),
    5: (-3.36549, 0.00229896, -4.428e-05, 1.10735e-06, -1.73401e-08),
    9: (-0.306895, -0.000266342, -6.16613e-06, 1.02159e-06, 2.49143e-07),
    14: (0.0, -1.32129e-05, 8.84512e-06, -3.60278e-07, 5.67504e-09),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (72.51541, 0.7, 2.14422),  # 1
        (39.51138, 2.5, 1.883),
        (-55.00216, d3, None),
        (-23.3642, 0.9, 1.85976),
        (5.36561, 0.9678, None),  # 5
        (7.68729, 1.7, 2.0017),
        (20.68962, d7, None),
        (INF, 0.0, None),
        (4.79509, 2.5, 1.85976),
        (44.30962, 0.4, 1.92286),  # 10
        (4.40867, 0.6, None),
        (45.74631, 1.5, 1.883),
        (-11.53971, d13, None),
        (-136.7389, 1.8, 1.8042),
        (-15.821, d15, None),  # 15
        (INF, 1.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8488252B2/example-ii-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=39.6208)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
