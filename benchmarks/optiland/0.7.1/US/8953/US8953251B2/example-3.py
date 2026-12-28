"""US8953251B2/example-3: zoom lens, 13 elements, 5.17 to 57.82 mm, f/3.41 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d24, d26, d28
    1: (5.17, 3.41, 33.09, 0.44, 5.44, 16.2, 3.13, 7.53, 6.09),
    2: (13.78, 4.89, 15.7, 5.04, 4.72, 4.23, 15.1, 7.08, 6.53),
    3: (57.82, 5.77, 3.83, 17.84, 0.74, 1.85, 17.48, 10.43, 3.19),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.00217063, -4.2755e-05, 7.68348e-06, -4.89239e-07, 1.51359e-08),
    17: (0.0662493, -2.27638e-04, 3.94832e-07, -1.54196e-07, -5.44903e-09),
    18: (0.0, -4.3892e-05, 4.64653e-06, -4.11975e-07, 0.0),
    21: (0.0, 2.41988e-04, 9.0858e-06, 7.24863e-08, 5.86327e-09),
}  # fmt: skip


def rows(d5, d11, d15, d24, d26, d28):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (38.333, 0.88, (1.84666, 23.9)),  # 1
        (20.393, 4.38, (1.48749, 70.2)),
        (270.389, 0.06, None),
        (22.406, 2.63, (1.7725, 49.6)),
        (121.516, d5, None),  # 5
        (81.75, 0.88, (1.85135, 40.1)),
        (5.63, 3.5, None),
        (-14.052, 0.5, (1.883, 40.8)),
        (62.414, 0.19, None),
        (15.831, 1.88, (1.95906, 17.5)),  # 10
        (-85.235, d11, None),
        (-119.71, 0.5, (1.48749, 70.2)),
        (52.711, 0.63, None),
        (INF, 7.75, (1.834, 37.2)),
        (INF, d15, None),  # 15
        (INF, 0.13, None),  # 16: stop
        (8.125, 2.38, (1.76802, 49.2)),
        (-339.468, 0.19, None),
        (10.87, 0.63, (1.90366, 31.3)),
        (6.175, 1.75, None),  # 20
        (603.604, 3.25, (1.58313, 59.4)),
        (-4.803, 0.5, (1.834, 37.2)),
        (-11.166, 0.75, None),
        (INF, d24, None),
        (-29.905, 0.5, (1.883, 40.8)),  # 25
        (-226.086, d26, None),
        (13.651, 2.63, (1.48749, 70.2)),
        (-42.986, d28, None),
        (INF, 0.38, (1.51633, 64.1)),
        (INF, 1.63, None),  # 30
        (INF, 0.63, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8953251B2/example-3")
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
