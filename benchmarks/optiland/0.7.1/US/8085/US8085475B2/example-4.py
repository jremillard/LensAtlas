"""US8085475B2/example-4: zoom lens, 15 elements, 7.2 to 13.602 mm, f/4.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d9, d13, d21, d23, d26
    1: (7.2001, 4.05005, 58.9987, 17.9459, 2.1001, 1.7, 4.8308, 15.372506),
    2: (9.896, 4.05027, None, 8.0821, 1.9877, 2.0393, 8.9439, 15.845907),
    3: (13.6017, 4.05142, None, 1.5843, 1.15, 1.7, 16.5218, 15.850761),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-0.441439, -3.541e-05, 1.15587e-07, -3.7411e-09, 2.31717e-11, -9.50173e-14),
    12: (0.0, 4.91209e-05, -2.40723e-06, 1.65752e-07, -4.61598e-09, 0.0),
    26: (0.0, 7.10598e-05, 6.08469e-08, -1.63689e-09, 4.66337e-11, -2.92076e-13),
}  # fmt: skip


def rows(d9, d13, d21, d23, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (33.73, 2.0, (1.8042, 46.5)),  # 1
        (20.5, 5.8599, None),
        (26.7738, 1.8, (1.8042, 46.5)),
        (16.1, 4.6431, None),
        (19.6, 1.55, (1.8047, 41)),  # 5
        (10.6947, 8.2691, None),
        (-298.8869, 1.2645, (1.497, 81.6)),
        (16.5741, 5.6677, (1.8061, 33.3)),
        (58.8412, d9, None),
        (19.4932, 0.7, (1.72342, 38)),  # 10
        (7.8055, 4.1682, (1.684, 31.3)),
        (65.511, 1.506, None),
        (INF, d13, None),  # 13: stop
        (268.5429, 0.7, (1.84666, 23.8)),
        (18.6754, 2.5199, (1.51823, 59)),  # 15
        (-12.4051, 0.7879, None),
        (-9.4711, 0.8, (1.5168, 64.2)),
        (12.0042, 3.7502, (1.497, 81.6)),
        (-17.2689, 0.2, None),
        (38.7677, 2.9444, (1.497, 81.6)),  # 20
        (-18.3476, d21, None),
        (33.881, 1.0, (1.58144, 40.9)),
        (19.7967, d23, None),
        (-205.2543, 1.0, (1.80518, 25.5)),
        (58.3121, 3.355, (1.525, 70.3)),  # 25
        (-23.1748, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8085475B2/example-4")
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
