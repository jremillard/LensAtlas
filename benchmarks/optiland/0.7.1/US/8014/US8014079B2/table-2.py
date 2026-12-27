"""US8014079B2/table-2: zoom lens, 9 elements, 4.614 to 34.576 mm, f/3.6 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d15, d17, d19
    1: (4.6144, 3.60485, 40.242, 0.3, 9.4785, 3.15, 3.8949, 4.5557, 0.901691),
    2: (12.6373, 5.00754, None, 7.1976, 1.8338, 3.15, 8.7628, 6.0178, 0.922871),
    3: (34.5762, 6.10263, None, 14.9737, 0.3, 1.47, 17.2798, 2.7659, 0.967033),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 9.73935e-06, 2.01529e-07, -6.57286e-09, 4.68826e-11, 1.10311e-12, -1.55602e-14),
    5: (0.0, -5.00762e-04, -6.90163e-05, 2.16078e-05, -3.70181e-06, 2.74194e-07, -7.99916e-09),
    11: (0.0, -2.89479e-04, 4.08999e-05, 1.11002e-06, -6.50928e-08, -3.06626e-10, -7.38863e-16),
    12: (0.0, 1.51249e-03, 1.03975e-04, -2.90138e-06, 7.94844e-07, -1.32978e-08, -1.27569e-15),
    16: (0.0, -6.52563e-04, 9.96884e-05, -7.95833e-06, 1.69209e-07, 0.0, 0.0),
    17: (0.0, -6.32636e-04, 9.7608e-05, -8.09954e-06, 1.75608e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (15.528, 0.5, (1.84666, 23.8)),  # 1
        (11.7392, 2.6087, (1.58332, 59.1)),
        (1209.6033, d3, None),
        (213.9719, 0.3, (1.8047, 41)),
        (4.3134, 2.3683, None),  # 5
        (-12.0292, 0.3, (1.74993, 45.4)),
        (56.7803, 0.2242, None),
        (13.6382, 0.9993, (1.99537, 20.7)),
        (-84.0416, d9, None),
        (INF, d10, None),  # 10: stop
        (5.1832, 3.4237, (1.51835, 70.3)),
        (-14.4673, 0.1114, None),
        (6.4142, 0.9474, (1.60602, 57.4)),
        (13.28, 0.3, (1.84666, 23.8)),
        (4.7113, d15, None),  # 15
        (21.1427, 1.3465, (1.51835, 70.3)),
        (-27.4022, d17, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8014079B2/table-2")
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
