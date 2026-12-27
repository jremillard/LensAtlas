"""US10606047B2/example-1: zoom lens, 18 elements, 16.4 to 34 mm, f/2.84 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d24, d32
    1: (16.4, 2.84, 53.9, 25.6, 3.0, 12.0, 27.56),
    2: (23.5, 2.89, None, 11.753, 11.057, 6.595, 34.986),
    3: (34.0, 2.9, None, 2.0, 14.758, 1.2, 50.202),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.39893e-06, -3.02265e-09, -3.9849e-12, 7.49728e-15),
    2: (-1.0, 1.03248e-05, -2.60887e-09, 1.01418e-10, -3.52377e-13),
    3: (0.0, -2.78891e-06, 8.09697e-10, 3.72105e-11, -1.98773e-13),
    24: (0.0, -1.69763e-06, -2.10001e-10, 9.14225e-12, -1.74272e-14),
    32: (0.0, 1.63396e-05, 8.5571e-09, 1.48907e-11, 9.87697e-15),
}  # fmt: skip


def rows(d8, d16, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (141.63094, 3.0, (1.7669, 46.9)),  # 1
        (16.7164, 12.038, None),
        (-163.31283, 1.7, (1.7669, 46.9)),
        (106.92575, 2.42, None),
        (-163.11816, 1.7, (1.497, 81.7)),  # 5
        (54.83939, 1.2, None),
        (48.77184, 5.134, (1.7552, 27.6)),
        (-212.53934, d8, None),
        (45.70675, 3.974, (1.64769, 33.7)),
        (-288.07145, 0.1, None),  # 10
        (48.60693, 1.0, (1.84666, 23.8)),
        (19.56306, 4.835, (1.60342, 38)),
        (60.48377, 5.686, None),
        (50.4832, 5.971, (1.497, 81.7)),
        (-36.76255, 1.4, (1.84666, 23.8)),  # 15
        (-56.36078, d16, None),
        (INF, 3.263, None),  # 17: stop
        (-44.67424, 1.3, (1.90366, 31.3)),
        (136.86704, 0.1, None),
        (78.75412, 3.763, (1.84666, 23.8)),  # 20
        (-61.79495, 2.0, None),
        (-66.55193, 1.3, (1.804, 46.6)),
        (33.85946, 3.577, (1.80518, 25.4)),
        (166.11512, d24, None),
        (32.35576, 7.398, (1.497, 81.7)),  # 25
        (-47.64507, 0.1, None),
        (44.76173, 8.068, (1.497, 81.7)),
        (-28.0, 1.5, (1.7495, 35.2)),
        (112.8798, 0.5, None),
        (62.06564, 6.433, (1.497, 81.7)),  # 30
        (-60.0, 2.0, (1.8061, 41)),
        (1756.27, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10606047B2/example-1")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
