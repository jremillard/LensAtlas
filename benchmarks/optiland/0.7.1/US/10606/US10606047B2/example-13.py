"""US10606047B2/example-13: zoom lens, 18 elements, 16.4 to 34 mm, f/2.87 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d23, d31
    1: (16.4, 2.87, 53.8, 25.6, 3.0, 12.0, 28.666),
    2: (23.5, 2.85, None, 11.405, 8.714, 6.408, 36.898),
    3: (34.0, 2.9, None, 2.0, 11.658, 1.2, 51.921),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.0535e-06, -2.11331e-09, -6.68909e-12, 8.48966e-15),
    2: (-1.0, 1.45018e-05, -7.42095e-09, 1.15879e-10, -4.19276e-13),
    3: (0.0, -1.74349e-06, 2.25437e-09, 1.8784e-11, -1.7357e-13),
    23: (0.0, -1.8897e-06, 2.6444e-09, -8.43108e-12, 3.31091e-14),
    31: (0.0, 1.40217e-05, 4.02684e-09, 2.45025e-11, -1.1873e-14),
}  # fmt: skip


def rows(d8, d16, d23, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (74.9892, 3.0, (1.7669, 46.9)),  # 1
        (16.7164, 13.914, None),
        (-200.0, 1.7, (1.7669, 46.9)),
        (74.41837, 3.254, None),
        (-113.97279, 1.7, (1.497, 81.7)),  # 5
        (51.25758, 1.218, None),
        (48.46513, 5.22, (1.7552, 27.6)),
        (-196.30825, d8, None),
        (51.66521, 3.926, (1.64769, 33.7)),
        (-186.59307, 0.1, None),  # 10
        (53.65429, 1.0, (1.84666, 23.8)),
        (20.79244, 4.835, (1.60342, 38)),
        (64.81668, 5.699, None),
        (39.17548, 6.856, (1.497, 81.7)),
        (-37.89813, 1.4, (1.84666, 23.8)),  # 15
        (-61.5166, d16, None),
        (INF, 3.263, None),  # 17: stop
        (-44.13789, 1.3, (1.90366, 31.3)),
        (70.52747, 4.187, (1.84666, 23.8)),
        (-53.20362, 1.5, None),  # 20
        (-87.8335, 1.3, (1.804, 46.6)),
        (30.11849, 3.688, (1.80518, 25.4)),
        (116.01616, d23, None),
        (33.04611, 7.402, (1.497, 81.7)),
        (-46.18687, 0.1, None),  # 25
        (45.89714, 8.06, (1.497, 81.7)),
        (-28.0, 1.5, (1.7495, 35.2)),
        (186.58716, 0.5, None),
        (75.28743, 5.93, (1.497, 81.7)),
        (-60.0, 2.0, (1.8061, 41)),  # 30
        (605.984, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10606047B2/example-13")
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
