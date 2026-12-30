"""Zoom lens, 9 elements, 4.33 to 17.19 mm, f/2.56 to 6.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d6, d15, d21
    1: (0.432994, 12.6475, 4.4871, 1.263164),
    2: (0.859991, 4.5853, 10.2014, 1.262811),
    3: (1.71903, 0.5, 21.6969, 1.261519),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8303, 0.00037109, 1.0258e-05, -1.196e-07, 5.0896e-09),
    7: (-0.5382, 2.392e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (22.4213, 1.0, 1.80139),  # 1
        (4.3737, 4.0, None),
        (-49.4891, 0.7, 1.48749),
        (23.3035, 0.1, None),
        (11.7857, 1.65, 1.84666),  # 5
        (40.9541, d6, None),
        (5.8535, 1.55, 1.80139),
        (57.7049, 0.6, None),
        (INF, -0.4, None),
        (6.5753, 1.7, 1.713),  # 10
        (-342.8658, 0.4, 2.0033),
        (4.1106, 0.4, None),
        (6.8134, 0.4, 1.883),
        (3.5914, 1.7, 1.51823),
        (-17.6104, d15, None),  # 15
        (16.3327, 1.6, 1.603),
        (-56.6611, 1.2188, None),
        (INF, 0.25, 1.5168),
        (INF, 0.5, None),
        (INF, 0.5, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7675688B2/example-3")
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
lens = build(table, epd=epd, angle=43.28)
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
