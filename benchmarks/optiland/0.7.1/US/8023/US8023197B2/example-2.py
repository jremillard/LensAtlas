"""US8023197B2/example-2: zoom lens, 11 elements, 6.9 to 65.89 mm, f/3.09 to 5.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d20, d23, d28
    1: (6.9, 3.09, 29.3, 0.94, 9.73, 15.65, 11.29, 7.06, 0.154857),
    2: (21.71, 3.83, 10.1, 6.59, 4.08, 5.24, 19.16, 9.55, 0.154876),
    3: (65.89, 5.18, 3.4, 10.48, 0.3, 0.5, 30.98, 2.48, 0.120608),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.721881, 1.01923e-05, 1.60897e-06, -6.61072e-08, 1.24904e-09),
    15: (-0.363771, -5.74951e-05, -4.44172e-07, -1.35331e-08, 0.0),
    16: (0.0, -3.49402e-06, -4.40871e-07, -1.94332e-08, 0.0),
    21: (0.368775, 1.59968e-05, -1.203e-07, 2.86299e-09, -3.14804e-12),
}  # fmt: skip


def rows(d5, d11, d13, d20, d23, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (34.609, 1.2, (1.84666, 23.8)),  # 1
        (18.687, 5.16, (1.5924, 68.3)),
        (3414.89, 0.05, None),
        (19.84, 3.2, (1.7725, 49.6)),
        (101.248, d5, None),  # 5
        (-243.064, 0.7, (1.883, 40.8)),
        (7.397, 3.42, None),
        (-17.791, 0.7, (1.7725, 49.6)),
        (25.431, 0.05, None),
        (16.268, 2.04, (1.92286, 18.9)),  # 10
        (-258.652, d11, None),
        (INF, 8.5, (1.834, 37.2)),
        (INF, d13, None),
        (INF, 0.0, None),  # 14: stop
        (10.373, 3.76, (1.6935, 53.2)),  # 15
        (-86.327, 1.74, None),
        (50.499, 0.7, (1.76182, 26.5)),
        (9.01, 0.52, None),
        (31.821, 1.77, (1.61272, 58.7)),
        (-35.124, d20, None),  # 20
        (16.819, 2.56, (1.6968, 55.5)),
        (-32.496, 0.6, (1.84666, 23.8)),
        (-725.734, d23, None),
        (INF, 0.31, (1.54427, 70.6)),
        (INF, 0.5, (1.494, 75)),  # 25
        (INF, 0.4, None),
        (INF, 0.5, (1.49831, 65.1)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8023197B2/example-2")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
