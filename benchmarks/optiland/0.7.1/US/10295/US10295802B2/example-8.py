"""US10295802B2/example-8: zoom lens, 18 elements, 7.299 to 14.026 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d10, d13, d22, d27, d34
    1: (7.299, 2.88, 59.95, 14.271, 9.057, 0.733, 0.5, 14.367431),
    2: (9.899, 2.88, None, 7.305, 6.973, 0.171, 9.75, 14.36748),
    3: (14.026, 2.88, None, 1.246, 3.474, 0.739, 23.631, 14.36714),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-5.1578, -2.6367e-05, 1.935e-07, -5.5344e-10, 8.6354e-13, -5.9596e-16),
    4: (-1.4638, -6.3458e-06, 6.5895e-07, -4.0609e-09, 1.8497e-11, -4.6613e-14),
    23: (0.0, 5.355e-05, 2.5268e-07, -1.1773e-09, 6.928e-11, 0.0),
    24: (0.0, 9.7341e-05, 5.2429e-07, -6.3742e-09, 1.3623e-10, 0.0),
    28: (0.0, -1.8653e-05, -1.7106e-07, -1.749e-10, -2.7884e-12, 0.0),
    34: (0.0, 4.9646e-05, 2.0461e-07, -4.7353e-09, 6.426e-11, -3.6929e-13),
}  # fmt: skip


def rows(d10, d13, d22, d27, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (32.958, 2.5, (1.72916, 54.68)),  # 1
        (22.0, 6.718, None),
        (14.65, 2.8, (1.497, 81.54)),
        (6.982, 6.128, None),
        (18.885, 1.5, (1.883, 40.76)),  # 5
        (12.192, 9.331, None),
        (-37.493, 1.15, (1.497, 81.54)),
        (23.368, 0.1, None),
        (20.92, 3.295, (1.90366, 31.32)),
        (65.843, d10, None),  # 10
        (45.61, 0.7, (1.90366, 31.32)),
        (14.567, 3.71, (1.762, 40.1)),
        (-61.117, d13, None),
        (INF, 3.233, None),  # 14: stop
        (558.614, 2.201, (1.497, 81.54)),  # 15
        (-18.807, 0.398, None),
        (-19.2, 0.7, (1.90366, 31.32)),
        (676.224, 0.422, None),
        (31.028, 4.5, (1.8081, 22.76)),
        (-51.532, 0.28, None),  # 20
        (-43.996, 0.7, (1.883, 40.76)),
        (43.492, d22, None),
        (17.431, 3.576, (1.497, 81.54)),
        (123.888, 0.1, None),
        (32.396, 0.7, (1.883, 40.76)),  # 25
        (12.894, 5.405, (1.497, 81.54)),
        (-20.35, d27, None),
        (25.139, 4.0, (1.497, 81.54)),
        (-60.137, 1.5, None),
        (-55.825, 0.7, (1.734, 51.47)),  # 30
        (40.354, 7.0, (1.497, 81.54)),
        (-17.122, 0.1, None),
        (-127.773, 1.2, (1.6935, 53.18)),
        (29.469, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10295802B2/example-8")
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
