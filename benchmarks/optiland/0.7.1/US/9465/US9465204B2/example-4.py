"""US9465204B2/example-4: zoom lens, 8 elements, 14.323 to 41.582 mm, f/3.65 to 5.8. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (14.323, 3.645, 41.85, 17.997, 1.268, 10.105),
    2: (24.252, 4.697, None, 7.188, 5.104, 13.679),
    3: (41.582, 5.798, None, 0.5, 11.309, 18.785),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.6785e-05, -8.8705e-07, -9.605e-10, -8.1513e-13),
    4: (0.0, 5.6775e-05, -1.1574e-06, -1.5695e-11, 0.0),
    7: (0.0, -2.4426e-05, -3.5991e-07, 1.4222e-08, -7.55e-10),
    8: (0.0, 8.751e-05, -3.4669e-07, 3.1047e-10, -5.2955e-10),
    13: (0.0, -4.2631e-04, 8.4142e-06, 8.5933e-08, -1.9e-09),
    14: (0.0, -4.7992e-04, 9.9258e-06, -5.6689e-08, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (44.846, 0.5, (1.7725, 49.6)),  # 1
        (10.08, 4.15, None),
        (-40.189, 0.76, (1.53071, 55.69)),
        (38.53, 0.19, None),
        (17.821, 1.7, (2.00069, 25.46)),  # 5
        (37.691, d6, None),
        (12.147, 2.711, (1.74156, 49.21)),
        (-62.74, 1.0, None),
        (INF, 1.12, None),  # 9: stop
        (136.852, 0.52, (1.74951, 35.33)),  # 10
        (6.962, 4.2, (1.497, 81.54)),
        (-15.588, d12, None),
        (47.328, 0.4, (1.53071, 55.69)),
        (10.352, d14, None),
        (-99.929, 2.3, (1.83481, 42.73)),  # 15
        (-26.85, 15.335, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9465204B2/example-4")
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
