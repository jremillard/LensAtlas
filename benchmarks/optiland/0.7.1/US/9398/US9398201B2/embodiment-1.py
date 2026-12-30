"""Zoom lens, 19 elements, 12.48 to 240 mm, f/3.64038 to 6.55288. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d14, d27, d29, d33, d35
    1: (3.42821, 0.45, 23.9411, 11.8655, 1.8889, 6.1681, 0.45, 14.507971),
    2: (9.56663, 31.9868, 6.2476, 1.5, 6.8936, 6.9778, 14.6346, 14.510476),
    3: (36.6251, 67.2115, 1.0, 1.5, 1.602, 13.0755, 35.3696, 14.515334),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 5.51279e-05, -5.81384e-07, -1.58186e-10, 9.96757e-13),
    9: (0.0, 2.18841e-05, -6.64572e-07, 0.0, 0.0),
    17: (0.0, 5.30316e-05, 2.63684e-08, 4.12965e-10, -2.28732e-12),
    23: (0.0, -2.98927e-05, -1.45365e-08, 0.0, 0.0),
    29: (0.0, -2.83493e-05, 1.25456e-07, -8.3723e-09, 8.44871e-11),
}  # fmt: skip


def rows(d5, d13, d14, d27, d29, d33, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (105.3521, 1.8, 1.69895),  # 1
        (62.6456, 6.2009, 1.437),
        (-397.5192, 0.2, None),
        (63.8236, 3.9427, 1.59282),
        (201.7142, d5, None),  # 5
        (96.5126, 1.0, 1.883),
        (12.4784, 7.3348, None),
        (-28.0639, 1.0, 1.772),
        (-98.3131, 0.2, None),
        (91.9808, 2.8959, 1.92286),  # 10
        (-32.5014, 1.7626, None),
        (-17.062, 0.7, 1.7725),
        (-38.5066, d13, None),
        (INF, d14, None),
        (16.7761, 3.3939, 1.58144),  # 15
        (5986.5737, 0.8, 1.772),
        (491.2528, 1.5585, None),
        (51.8443, 3.4329, 1.497),
        (-26.0553, 0.6552, None),
        (522.1271, 0.6091, 1.90366),  # 20
        (12.8813, 2.177, 1.5168),
        (24.5575, 0.9031, None),
        (21.2531, 5.219, 1.525),
        (-14.3943, 0.6, 1.59551),
        (-31.3774, 1.2106, None),  # 25
        (-634.5972, 1.7718, 1.51823),
        (-29.0653, d27, None),
        (51.7367, 0.6, 1.55332),
        (11.8336, d29, None),
        (-15.9728, 0.6, 1.7725),  # 30
        (-36.8441, 0.2, None),
        (112.0332, 1.3643, 1.72825),
        (-129.4867, d33, None),
        (-133.4596, 2.3961, 1.7495),
        (-35.0846, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9398201B2/embodiment-1")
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
lens = build(table, epd=epd, angle=44.1636)
out["ih"] = chief_ray_height(lens)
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
