"""US8325425B2/table-5: zoom lens, 8 elements, 6.796 to 44.472 mm, f/3.44 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (6.7963, 3.43627, 32.0601, 0.5, 17.5535, 3.9343, 6.364, 0.498413),
    2: (17.3331, 3.88419, None, 11.3199, 5.304, 3.8667, 8.7933, 0.537544),
    3: (44.472, 5.87738, None, 18.7857, 1.45, 18.8854, 2.5369, 0.506329),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -7.92798e-05, 1.31994e-06, 0.0, 0.0),
    5: (-1.64472, 8.04967e-04, -4.09967e-06, 9.96207e-08, 3.79729e-09),
    9: (-0.385474, 7.27041e-05, 1.43854e-05, -3.37492e-06, 3.295e-07),
    14: (0.0, 4.52987e-05, 3.58657e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (22.9844, 0.8, (2.0017, 20.6)),  # 1
        (17.06934, 3.0, (1.8042, 46.5)),
        (88.78142, d3, None),
        (-221.4052, 1.0, (1.85976, 40.6)),
        (5.56527, 1.3922, None),  # 5
        (8.04492, 1.7, (2.0017, 20.6)),
        (14.3527, d7, None),
        (INF, 0.0, None),  # 8: stop
        (4.58023, 2.5, (1.77377, 47.2)),
        (13.17091, 0.4, (1.84666, 23.8)),  # 10
        (3.98157, 0.5, None),
        (11.32115, 1.5, (1.8042, 46.5)),
        (-172.1362, d13, None),
        (15.8459, 1.8, (1.8042, 46.5)),
        (696.2075, d15, None),  # 15
        (INF, 1.0, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8325425B2/table-5")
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
