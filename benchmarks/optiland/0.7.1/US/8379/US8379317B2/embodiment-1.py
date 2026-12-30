"""Zoom lens, 11 elements, 4.7866 to 21.7424 mm, f/2.40244 to 4.84039. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter, d2, d8, d19, d21
    1: (1.99239, 0.2508, 22.1323, 2.6591, 3.881035),
    2: (3.16576, 3.0722, 7.7832, 6.3293, 5.016496),
    3: (4.49187, 5.8028, 0.5039, 16.6663, 5.178561),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (4.81915, -0.000140483, 2.44424e-06, 2.91612e-08, -5.16642e-10),
    6: (0.0, -0.000207167, -2.33689e-06, 2.03945e-07, -3.22758e-09),
    11: (0.0, -0.0003449, -7.00104e-06, -2.70187e-06, 1.79925e-07),
}  # fmt: skip


def rows(d2, d8, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (43.07, 2.429, 1.86746),  # 1
        (-171.162, d2, None),
        (-145.351, 0.4, 1.79796),
        (11.487, 2.39, None),
        (78.378, 0.5, 1.69384),  # 5
        (8.104, 1.549, None),
        (10.908, 1.614, 1.99),
        (21.165, d8, None),
        (6.607, 1.729, 1.88312),
        (49.036, 0.15, None),  # 10
        (6.552, 1.622, 1.772),
        (-26.734, 0.008, 1.56732),
        (-26.734, 0.3, 1.91193),
        (4.004, 1.444, None),
        (INF, 2.834, None),  # 15
        (-4.725, 0.4, 1.487),
        (-6.853, 0.1, None),
        (32.395, 1.115, 1.48778),
        (-9.163, d19, None),
        (10.764, 1.276, 1.59684),  # 20
        (37.041, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8379317B2/embodiment-1")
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
lens = build(table, epd=epd, angle=41.025)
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
