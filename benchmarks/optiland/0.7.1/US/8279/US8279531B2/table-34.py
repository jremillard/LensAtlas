"""US8279531B2/table-34: zoom lens, 9 elements, 5.06 to 22.062 mm, f/3.42 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d15, d17, d21
    1: (5.06, 3.41995, 40.9469, 17.0121, 3.6, 2.6796, 0.382601),
    2: (10.9694, 5.39056, None, 8.217, 4.9358, 10.1389, 0.34533),
    3: (22.0616, 6.10017, None, 0.9, 12.0735, 10.3182, 0.365052),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.80957e-05, 5.75334e-06, -4.57318e-08, 0.0),
    2: (0.0, -1.53579e-04, 3.15322e-06, 1.87487e-07, -2.34224e-09),
    9: (0.272796, -2.60368e-04, -6.79034e-06, 8.12022e-08, -4.68069e-09),
    14: (0.0, -6.83488e-04, -2.1864e-06, -2.68525e-07, 0.0),
    16: (0.0, -1.22448e-05, -4.57264e-06, -6.2766e-09, 0.0),
    18: (0.0, 1.96392e-04, -4.52179e-06, -2.5022e-07, 0.0),
    19: (0.0, 5.97787e-04, -2.33004e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (32.169, 0.5, (1.85976, 40.6)),  # 1
        (8.6754, 2.4, None),
        (INF, 8.2, (1.90366, 31.3)),
        (INF, 1.9465, None),
        (-8.3676, 0.4, (1.72916, 54.7)),  # 5
        (80.2664, 1.3162, (1.84666, 23.8)),
        (-17.3331, d7, None),
        (INF, -0.2, None),  # 8: stop
        (7.3514, 3.6217, (1.51443, 63.3)),
        (-23.0686, 0.3, None),  # 10
        (13.5518, 1.9876, (1.497, 81.6)),
        (-13.3455, 0.4, (1.8061, 33.3)),
        (11.422, 0.8679, None),
        (12.6419, 1.8153, (1.51443, 63.3)),
        (-16.0029, d15, None),  # 15
        (-30.4499, 1.0, (1.60602, 57.4)),
        (8.1558, d17, None),
        (20.7954, 2.753, (1.60602, 57.4)),
        (-16.9168, 3.0, None),
        (INF, 0.9, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8279531B2/table-34")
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
