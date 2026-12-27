"""US8019211B2/example-3: zoom lens, 16 elements, 7.096 to 13.8 mm, f/3.58 to 4.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d10, d12, d13, d22, d29
    1: (7.0965, 3.57987, 59.2169, 22.4, 2.74, 4.952, 0.5, 16.064353),
    2: (9.7, 3.85571, None, 11.2, 4.1149, 2.7031, 1.3753, 19.492866),
    3: (13.8, 4.38377, None, 2.2, 4.2556, 1.5, 3.2933, 23.395009),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 2.98677e-05, -6.40986e-08, 1.57357e-10, -5.26237e-14, 0.0, 0.0),
    8: (1.84727, -4.99906e-05, -5.14602e-07, -1.15207e-09, 3.85257e-11, -3.69515e-13, 4.16094e-16),
    29: (0.0, 6.21262e-05, 2.57957e-07, -3.31437e-09, 3.05951e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d12, d13, d22, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (29.1027, 2.0, (1.8042, 46.5)),  # 1
        (18.7246, 6.6281, None),
        (33.7235, 2.0, (1.8047, 41)),
        (17.7551, 3.0792, None),
        (21.4976, 1.0, (1.7725, 49.6)),  # 5
        (11.94, 7.6696, None),
        (-70.2252, 1.5, (1.72916, 54.7)),
        (19.8655, 1.8803, None),
        (39.8018, 3.1182, (1.81888, 28.9)),
        (-65.7162, d10, None),  # 10
        (31.2804, 1.549, (1.73511, 53.9)),
        (-97.3143, d12, None),
        (INF, d13, None),  # 13: stop
        (63.3659, 2.3999, (1.61763, 60.5)),
        (-11.4725, 0.7, (1.81825, 30.9)),  # 15
        (9.3568, 2.9955, (1.84666, 23.8)),
        (-25.2881, 0.2, None),
        (31.6786, 3.2033, (1.50775, 68.3)),
        (-8.8322, 0.7, (1.81167, 33.2)),
        (21.3666, 0.5858, None),  # 20
        (27.3139, 3.7305, (1.56303, 53.5)),
        (-10.9319, d22, None),
        (-24.8048, 0.8, (1.7169, 35.7)),
        (64.1471, 0.8332, None),
        (59.6449, 1.0, (1.8055, 40.2)),  # 25
        (13.8071, 4.9545, (1.68606, 48.2)),
        (-14.148, 0.2, None),
        (-16.2797, 1.2, (1.8047, 41)),
        (-41.4074, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8019211B2/example-3")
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
