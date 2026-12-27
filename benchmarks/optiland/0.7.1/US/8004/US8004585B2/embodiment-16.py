"""US8004585B2/embodiment-16: zoom lens, 17 elements, 12.361 to 58.018 mm, f/3.51 to 5.78. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d13, d15, d20, d28
    1: (12.3606, 3.51495, 44.6324, 0.2654, 12.2765, 2.472, 5.1115, 14.96775),
    2: (26.7881, 4.68243, None, 12.349, 5.4088, 3.1413, 1.784, 26.135931),
    3: (58.0176, 5.78475, None, 24.4182, 1.3371, 3.1493, 1.0894, 39.067531),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (-0.291122, -4.87111e-05, 3.58272e-07, -3.9897e-08, 8.17183e-10, -7.54821e-12),
    14: (0.0, 1.14498e-04, -5.87437e-06, 5.18078e-07, -5.23207e-09, 0.0),
    15: (0.0, 1.17386e-04, -4.48009e-06, 4.23034e-07, -2.80694e-09, 0.0),
    21: (-0.126649, -4.33738e-05, 2.51212e-06, -1.02847e-07, 2.39403e-09, -1.16446e-11),
    22: (-0.478064, 4.82511e-06, 2.51419e-06, -9.22663e-08, 1.63502e-09, 0.0),
}  # fmt: skip


def rows(d5, d13, d15, d20, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (80.0, 1.2, (1.84666, 23.8)),  # 1
        (41.5834, 3.9083, (1.62299, 58.1)),
        (144.8492, 0.1, None),
        (37.0661, 3.9265, (1.72916, 54.7)),
        (141.9065, d5, None),  # 5
        (33.7587, 0.7, (1.883, 40.8)),
        (8.4683, 5.1985, None),
        (-20.5563, 0.6, (1.72916, 54.7)),
        (13.2252, 0.01, (1.56732, 42.8)),
        (13.2252, 1.4702, (1.94595, 18)),  # 10
        (21.7316, 0.1, None),
        (13.4908, 1.9459, (1.684, 31.3)),
        (60.4879, d13, None),
        (46.4379, 1.5753, (1.68863, 52.8)),
        (-30.2808, d15, None),  # 15
        (INF, 1.5, None),  # 16: stop
        (11.0799, 4.9353, (1.6173, 50.7)),
        (-19.3576, 0.01, (1.56732, 42.8)),
        (-19.3576, 0.6, (1.8061, 33.3)),
        (12.2742, d20, None),  # 20
        (15.1712, 4.1175, (1.6082, 57.8)),
        (-15.6891, 0.1, None),
        (-101.9933, 3.8136, (1.48749, 70.4)),
        (-8.9516, 0.01, (1.56732, 42.8)),
        (-8.9516, 0.7, (1.8061, 33.3)),  # 25
        (19.6182, 2.7237, None),
        (34.1, 2.8745, (1.84666, 23.8)),
        (-50.8828, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004585B2/embodiment-16")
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
