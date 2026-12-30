"""Zoom lens, 13 elements, 14.26 to 99.06 mm, f/3.6 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d12, d18, d20, d24, d26
    1: (3.96111, 2.249, 26.227, 2.373, 2.805, 13.702, 1.109783),
    2: (7.518, 14.243, 8.973, 4.308, 8.179, 14.289, 1.197581),
    3: (18.0109, 28.562, 2.081, 14.711, 2.115, 13.631, 1.055071),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, -5.4651e-06, 1.0123e-07, 9.6859e-09),
    15: (0.0, 8.2055e-05, 1.3694e-07, 9.7214e-09),
    19: (0.0, -0.00011413, -7.1734e-07, 0.0),
    20: (0.0, -0.00011072, -4.8996e-07, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d20, d24, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (45.466, 1.2, 1.8467),  # 1
        (31.613, 5.943, 1.497),
        (250.961, 0.1, None),
        (44.01, 3.874, 1.6968),
        (226.794, d5, None),  # 5
        (-851.489, 0.8, 1.9108),
        (10.873, 4.711, None),
        (-35.933, 0.8, 1.8042),
        (443.298, 0.166, None),
        (20.941, 2.943, 1.9229),  # 10
        (-82.2, 0.8, 1.8348),
        (37.313, d12, None),
        (INF, 0.1, None),
        (16.355, 4.031, 1.7308),
        (-24.902, 2.084, None),  # 15
        (-24.142, 1.883, 1.9037),
        (13.821, 6.282, 1.497),
        (-11.79, d18, None),
        (-802.917, 4.2, 1.5891),
        (-35.42, d20, None),  # 20
        (-86.192, 0.8, 1.8348),
        (21.05, 3.674, None),
        (44.976, 2.646, 1.673),
        (-88.794, d24, None),
        (INF, 4.2, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10007099B2/example-2")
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
lens = build(table, epd=epd, angle=37.182)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
