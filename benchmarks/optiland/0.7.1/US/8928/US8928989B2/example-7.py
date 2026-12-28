"""US8928989B2/example-7: zoom lens, 12 elements, 5.13 to 48.6 mm, f/3.6 to 5.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d21, d24, d26
    1: (5.13, 3.6, 33.31, 0.69, 4.06, 13.37, 10.39, 4.19, 0.503149),
    2: (14.47, 4.86, 14.99, 6.04, 1.1, 3.6, 16.25, 8.1, 0.497962),
    3: (48.6, 5.74, 4.56, 14.57, 0.06, -0.15, 26.49, 1.61, 0.501656),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-0.0122408, -7.64686e-05, 0.0, 0.0),
    14: (-1.76907, 7.06284e-05, 3.37752e-06, -2.21321e-07),
    15: (23734900.0, -1.08046e-04, 0.0, 0.0),
    19: (10.985, 1.34385e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d21, d24, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (41.911, 1.0, (1.84666, 23.9)),  # 1
        (20.801, 4.0, (1.618, 63.3)),
        (238.63, 0.1, None),
        (19.108, 2.6, (1.7725, 49.6)),
        (62.702, d5, None),  # 5
        (117.905, 0.8, (1.85135, 40.1)),
        (5.896, 3.6, None),
        (-11.312, 0.6, (1.883, 40.8)),
        (34.929, 0.1, None),
        (20.923, 1.8, (1.94595, 18)),  # 10
        (-30.404, d11, None),
        (INF, 8.0, (1.834, 37.2)),
        (INF, d13, None),
        (9.554, 2.3, (1.55332, 71.7)),
        (-12766.102, 1.0, None),  # 15
        (INF, 1.0, None),  # 16: stop
        (9.588, 0.7, (1.84666, 23.9)),
        (7.082, 0.7, None),
        (19.688, 2.0, (1.55332, 71.7)),
        (-5.16, 0.6, (1.7725, 49.6)),  # 20
        (-13.876, d21, None),
        (12.12, 2.2, (1.7725, 49.6)),
        (30.4, 0.7, (1.94595, 18)),
        (18.947, d24, None),
        (INF, 1.0, (1.51633, 64.1)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8928989B2/example-7")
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
