"""US8149515B2/example-2: zoom lens, 11 elements, 7.01 to 65.96 mm, f/3.1 to 5.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d21, d24
    1: (7.01, 3.1, 29.4, 0.6, 10.35, 17.12, 13.24, 6.36),
    2: (21.57, 3.89, None, 6.72, 4.22, 7.3, 20.99, 8.39),
    3: (65.96, 5.18, None, 10.64, 0.3, 1.8, 33.03, 1.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.683889, -1.74588e-05, 9.12125e-08, -1.91282e-08, 2.60759e-10),
    14: (-0.325539, -3.65995e-05, -4.25045e-07, 8.37541e-10, 0.0),
    20: (-1.63218, -3.18974e-05, 2.69537e-06, -2.51783e-07, 8.9954e-09),
    22: (0.187341, 1.91454e-05, -3.21895e-08, 7.8414e-09, -1.51657e-10),
}  # fmt: skip


def rows(d5, d11, d13, d21, d24):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (41.884, 1.2, (1.84666, 23.8)),  # 1
        (20.833, 5.47, (1.59201, 67)),
        (-277.257, 0.05, None),
        (20.346, 3.2, (1.7725, 49.6)),
        (100.018, d5, None),  # 5
        (106.955, 0.7, (1.883, 40.8)),
        (8.569, 3.48, None),
        (-14.591, 0.55, (1.883, 40.8)),
        (21.803, 0.16, None),
        (16.325, 1.93, (2.14352, 17.8)),  # 10
        (377.967, d11, None),
        (INF, 8.5, (1.834, 37.2)),
        (INF, d13, None),
        (8.183, 2.76, (1.6935, 53.2)),
        (-156.084, 0.59, None),  # 15
        (INF, 0.61, None),
        (150.002, 0.7, (1.8061, 33.3)),
        (7.604, 1.56, None),
        (INF, 0.88, None),  # 19: stop
        (17.059, 1.93, (1.497, 81.6)),  # 20
        (-27.419, d21, None),
        (17.766, 2.71, (1.6935, 53.2)),
        (-25.209, 0.6, (1.84666, 23.8)),
        (-296.53, d24, None),
        (INF, 0.31, (1.54427, 70.6)),  # 25
        (INF, 0.5, (1.494, 75)),
        (INF, 0.4, None),
        (INF, 0.5, (1.49831, 65.1)),
        (INF, 0.74, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8149515B2/example-2")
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
