"""US8325425B2/table-8: zoom lens, 8 elements, 6.798 to 44.474 mm, f/3.4 to 4.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (6.7983, 3.40234, 32.053, 0.6, 14.7539, 2.5571, 7.6688, 0.502632),
    2: (17.3294, 3.91077, None, 11.2009, 5.4351, 3.2145, 9.7429, 0.527282),
    3: (44.4739, 4.59471, None, 20.8199, 1.45, 13.2, 2.5063, 0.503368),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.27928e-06, 3.00081e-10, 0.0, 0.0),
    4: (0.0, 5.20294e-05, -4.16769e-08, 0.0, 0.0),
    5: (-2.47053, 2.06679e-03, -2.74077e-05, 6.95651e-07, -4.23395e-09),
    9: (-0.461701, 8.60229e-05, 2.31646e-05, -4.52966e-06, 4.13883e-07),
    14: (0.0, 2.57276e-05, 3.06354e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (21.11164, 0.8, (2.0017, 20.6)),  # 1
        (15.12358, 2.5, (1.8042, 46.5)),
        (88.24478, d3, None),
        (-69.21321, 1.0, (1.85976, 40.6)),
        (4.93236, 1.0957, None),  # 5
        (7.22589, 1.7, (2.0017, 20.6)),
        (14.3527, d7, None),
        (INF, 0.0, None),  # 8: stop
        (4.94313, 2.1, (1.77377, 47.2)),
        (10.82877, 0.8, (1.92286, 20.9)),  # 10
        (4.47121, 0.5, None),
        (11.90782, 1.5, (1.8042, 46.5)),
        (-39.79054, d13, None),
        (20.42889, 1.8, (1.8042, 46.5)),
        (-248.534, d15, None),  # 15
        (INF, 1.0, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8325425B2/table-8")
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
