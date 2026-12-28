"""US8928989B2/example-2: zoom lens, 13 elements, 4.9 to 41.76 mm, f/3.29 to 6.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d23, d25, d27, d31
    1: (4.9, 3.29, 34.25, 0.8, 4.56, 12.34, 1.65, 4.68, 8.55, 0.500129),
    2: (14.24, 4.69, 15.22, 8.56, 0.88, 4.83, 9.16, 8.13, 5.1, 0.485141),
    3: (41.76, 6.07, 5.3, 17.3, 0.81, 0.4, 13.59, 10.81, 2.42, 0.458433),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -5.94099e-05, -2.81478e-06, 1.22686e-07, -2.51021e-09),
    16: (-0.343698, -3.65178e-05, -7.24008e-07, 1.2083e-08, 0.0),
    17: (-30.2555, 2.39378e-05, 0.0, 0.0, 0.0),
    26: (0.0, -6.71413e-05, -5.68829e-07, 6.2134e-09, 0.0),
}  # fmt: skip


def rows(d5, d11, d15, d23, d25, d27, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (32.569, 1.2, (1.84666, 23.9)),  # 1
        (19.807, 3.6, (1.59282, 68.6)),
        (69.358, 0.11, None),
        (23.456, 2.7, (1.7725, 49.6)),
        (73.065, d5, None),  # 5
        (117.517, 1.2, (1.864, 40.6)),
        (6.215, 3.73, None),
        (-12.077, 0.7, (1.883, 40.8)),
        (30.45, 0.12, None),
        (18.308, 2.0, (1.92286, 18.9)),  # 10
        (-26.183, d11, None),
        (INF, 8.0, None),
        (INF, 0.69, None),
        (-25.508, 0.65, (1.7725, 49.6)),
        (-49.142, d15, None),  # 15
        (9.848, 2.1, (1.55332, 71.7)),
        (-34.828, 1.11, None),
        (INF, 1.11, None),  # 18: stop
        (12.978, 0.65, (1.84666, 23.9)),
        (8.181, 1.63, None),  # 20
        (15.449, 2.9, (1.48749, 70.2)),
        (-8.986, 0.65, (1.883, 40.8)),
        (-14.14, d23, None),
        (-49.593, 0.8, (1.60311, 60.6)),
        (12.334, d25, None),  # 25
        (14.792, 3.0, (1.48749, 70.2)),
        (-15.612, d27, None),
        (INF, 0.3, (1.51633, 64.1)),
        (INF, 1.5, None),
        (INF, 0.5, (1.51633, 64.1)),  # 30
        (INF, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8928989B2/example-2")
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
