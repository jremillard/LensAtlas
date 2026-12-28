"""US9429767B2/table-16: zoom lens, 10 elements, 4.1 to 19.6 mm, f/2.48 to 5.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d16, d20, d26
    1: (4.1, 2.48, 37.36, 14.081, 1.659, 1.5, 0.370955),
    2: (8.96, 3.96, 19.07, 6.907, 2.024, 8.308, 0.376201),
    3: (19.6, 5.76, 8.91, 0.298, 12.581, 4.362, 0.374465),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.09595e-03, 4.96628e-05, -2.57715e-07, -1.19594e-08),
    2: (-0.0698, -1.32086e-03, 1.33655e-05, 6.99625e-07, 1.33896e-07),
    7: (0.0, 9.91934e-05, -1.0002e-05, -3.59431e-07, 1.74622e-07),
    8: (0.0, -1.30697e-04, -1.63717e-05, 1.08982e-06, 4.39031e-08),
    10: (-3.3623, 1.85333e-03, -6.58959e-05, 3.52759e-06, -1.25428e-07),
    11: (0.0, 5.28876e-04, -1.27476e-05, 1.32819e-06, -8.61335e-08),
    19: (0.0, -8.65399e-04, -5.80561e-05, 2.49987e-05, -2.26402e-06),
    20: (0.0, -5.5453e-04, -3.316e-05, 2.02614e-05, -1.86428e-06),
    21: (0.0, 5.2443e-04, -3.19902e-04, 1.90131e-05, -9.37217e-07),
    22: (0.0, 8.45259e-04, -3.06099e-04, 1.49379e-05, -5.42697e-07),
}  # fmt: skip


def rows(d8, d16, d20, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (497.893, 0.4, (1.62263, 58.2)),  # 1
        (4.978, 1.9, None),
        (INF, 4.0, (2.001, 29.1)),
        (INF, -0.018, None),
        (38.486, 1.088, (1.94594, 18)),  # 5
        (-25.277, 0.35, None),
        (-14.534, 0.6, (1.88202, 37.2)),
        (95.981, d8, None),
        (INF, 0.0, None),  # 9: stop
        (5.567, 1.967, (1.55332, 71.7)),  # 10
        (-16.13, 0.167, None),
        (9.737, 1.359, (1.497, 81.6)),
        (-69.346, 0.762, (1.91082, 35.3)),
        (5.105, 0.618, None),
        (8.456, 1.428, (1.59349, 67)),  # 15
        (-12.579, d16, None),
        (-11.55, 0.636, (1.92286, 20.9)),
        (-7.904, 0.727, None),
        (-10.757, 0.5, (1.80139, 45.5)),
        (20.576, d20, None),  # 20
        (-499.34, 1.526, (1.54358, 55.7)),
        (-10.652, 0.87, None),
        (INF, 4.6, (1.7725, 49.6)),
        (INF, 0.2, None),
        (INF, 0.21, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9429767B2/table-16")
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
