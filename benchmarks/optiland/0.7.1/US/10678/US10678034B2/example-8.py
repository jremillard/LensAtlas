"""US10678034B2/example-8: zoom lens, 18 elements, 16.4 to 34 mm, f/2.84 to 2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d13, d16, d21, d24, d32
    1: (16.4, 2.84, 54.1, 22.206, 11.561, 3.0, 2.0, 14.997, 26.203),
    2: (23.5, 2.84, None, 10.203, 4.934, 11.883, 4.717, 10.421, 30.775),
    3: (34.0, 2.89, None, 2.0, 5.407, 19.173, 8.936, 1.2, 40.005),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.39337e-06, -1.56403e-09, -2.43613e-12, 5.76634e-15),
    2: (-1.0, 6.81735e-06, -4.70283e-09, 9.66754e-11, -2.75609e-13),
    3: (0.0, -2.75105e-06, -4.68963e-09, 6.12032e-11, -2.3991e-13),
    21: (0.0, 2.96251e-06, -3.94707e-09, 1.5198e-11, -4.38181e-14),
    24: (0.0, -3.46562e-06, 2.48929e-09, 1.127e-11, -3.06893e-14),
    27: (0.0, 1.85219e-06, -2.91274e-09, -1.4345e-11, 1.77124e-14),
    32: (0.0, 1.48107e-05, 7.00561e-09, -1.17225e-11, 8.02298e-14),
}  # fmt: skip


def rows(d8, d13, d16, d21, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (208.623, 3.0, (1.7669, 46.9)),  # 1
        (16.7164, 11.616, None),
        (-175.02069, 1.7, (1.7669, 46.9)),
        (110.47412, 1.976, None),
        (-309.93761, 1.7, (1.497, 81.7)),  # 5
        (50.80447, 1.826, None),
        (48.81082, 5.374, (1.7552, 27.6)),
        (-305.35584, d8, None),
        (44.0073, 5.08, (1.64769, 33.7)),
        (-220.95399, 0.1, None),  # 10
        (45.68721, 1.0, (1.84666, 23.8)),
        (18.95011, 4.835, (1.60342, 38)),
        (51.37666, d13, None),
        (52.59784, 6.421, (1.497, 81.7)),
        (-32.17632, 1.4, (1.84666, 23.8)),  # 15
        (-47.86287, d16, None),
        (INF, 3.263, None),  # 17: stop
        (-46.5703, 1.3, (1.90366, 31.3)),
        (-281.42063, 0.1, None),
        (109.62358, 3.171, (1.84666, 23.8)),  # 20
        (-72.38183, d21, None),
        (-78.11006, 1.3, (1.804, 46.6)),
        (29.63097, 3.221, (1.80518, 25.4)),
        (65.36297, d24, None),
        (33.81626, 7.605, (1.497, 81.7)),  # 25
        (-44.63696, 0.1, None),
        (86.44474, 7.374, (1.497, 81.7)),
        (-28.0, 1.5, (1.7495, 35.2)),
        (-250.50625, 0.5, None),
        (46.8411, 6.39, (1.497, 81.7)),  # 30
        (-60.0, 2.0, (1.8061, 41)),
        (122.72298, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10678034B2/example-8")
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
