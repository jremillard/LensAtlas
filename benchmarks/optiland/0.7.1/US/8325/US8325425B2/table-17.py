"""US8325425B2/table-17: zoom lens, 8 elements, 5.538 to 36.225 mm, f/3.29 to 5.8. Optiland 0.7.1.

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
    1: (5.5377, 3.2949, 37.8649, 0.5, 16.2704, 3.8899, 4.8791, 0.511974),
    2: (14.1127, 3.8442, None, 11.0956, 5.0362, 4.839, 7.0627, 0.52752),
    3: (36.2248, 5.79699, None, 19.1926, 1.45, 17.2154, 2.6761, 0.52445),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.38654e-04, -2.03482e-06, 1.30075e-08, 0.0),
    5: (-2.38369, 1.55078e-03, -1.46113e-05, 2.67367e-07, -2.02236e-09),
    9: (-0.410236, 2.0227e-05, 2.52654e-05, -7.12069e-06, 8.11753e-07),
    14: (0.0, 5.64788e-05, 4.75905e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (25.3139, 0.8, (1.92286, 20.9)),  # 1
        (18.37307, 2.9, (1.7725, 49.6)),
        (127.0912, d3, None),
        (-72.33967, 0.95, (1.85976, 40.6)),
        (5.53361, 1.5088, None),  # 5
        (8.10144, 1.7, (2.14422, 17.5)),
        (12.83109, d7, None),
        (INF, 0.0, None),  # 8: stop
        (4.58126, 2.45, (1.80139, 45.4)),
        (12.89458, 0.5, (1.92286, 20.9)),  # 10
        (4.09435, 0.48, None),
        (12.11282, 1.5, (1.8042, 46.5)),
        (-29.99816, d13, None),
        (16.30826, 1.7, (1.8208, 42.7)),
        (-204.4906, d15, None),  # 15
        (INF, 1.0, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8325425B2/table-17")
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
