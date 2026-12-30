"""Zoom lens, 10 elements, 16.48 to 48.5 mm, f/3.55 to 6.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d5, d14, d16, d18
    1: (4.64225, 23.92, 5.33, 3.62, 10.455463),
    2: (6.76983, 6.34, 9.36, 12.37, 10.462402),
    3: (7.57812, 2.0, 11.5, 18.77, 10.466219),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 4.4761e-05, 3.37093e-08, 2.20559e-10, -1.76168e-12),
    6: (0.0, -6.44422e-06, -3.63219e-07, 1.0386e-08, -1.25875e-10),
    13: (0.0, -0.000114297, 6.12084e-07, -7.62496e-08, 2.35513e-09),
    15: (0.0, -0.000132259, 3.59497e-06, -3.3448e-08, 6.16335e-11),
    16: (0.0, -8.78501e-05, 3.61823e-06, -5.19557e-08, 2.89309e-10),
}  # fmt: skip


def rows(d5, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (149.5188, 1.2, 1.83481),  # 1
        (13.5237, 0.1, 1.56093),
        (12.2879, 4.97, None),
        (18.9482, 2.47, 1.92286),
        (28.9505, d5, None),  # 5
        (13.5032, 1.0, 1.83441),
        (11.0874, 3.3, 1.72916),
        (22.365, 1.5, None),
        (INF, 1.92, None),
        (8.9895, 0.7, 1.953747),  # 10
        (6.4452, 4.4, 1.496997),
        (-92.6886, 1.5, None),
        (12.5893, 0.9, 1.801387),
        (10.8067, d14, None),
        (-25.957, 1.0, 1.801387),  # 15
        (50.0, d16, None),
        (9009.6763, 4.17, 1.953747),
        (-37.5109, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11966032B2/example-5")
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
lens = build(table, epd=epd, angle=43.695)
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
