"""US8498057B2/embodiment-5: zoom lens, 6 elements, 4.7 to 22.7 mm, f/3.3 to 6.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d16
    1: (4.7, 3.3, 42.5, 16.694, 2.88, 3.622, 0.590368),
    2: (10.3, 4.9, 21.9, 5.676, 9.796, 2.96, 0.590428),
    3: (22.7, 6.6, 10.2, 0.518, 22.879, 1.799, 0.590203),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.389e-06, -6.608e-06, 5.661e-07, -1.073e-08),
    4: (0.0, -2.93e-04, -5.99e-06, 4.727e-07, -1.334e-08),
    9: (0.0, -1.172e-03, 8.11e-05, -3.398e-05, 2.279e-06),
    10: (0.0, 3.265e-04, 3.387e-04, -9.067e-05, 7.777e-06),
    11: (0.0, 2.356e-04, 4.818e-06, 8.105e-08, -5.322e-09),
    12: (0.0, 6.869e-04, -1.9e-05, 1.143e-06, -2.409e-08),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-154.675, 0.7, (1.72916, 54.7)),  # 1
        (6.745, 1.67, None),
        (12.843, 2.03, (1.6355, 23.9)),
        (41.491, d4, None),
        (INF, 0.55, None),  # 5: stop
        (5.893, 2.39, (1.883, 40.8)),
        (-14.35, 0.7, (1.92286, 20.9)),
        (31.828, 0.1, None),
        (6.507, 1.0, (1.60641, 27.2)),
        (3.785, d10, None),  # 10
        (65.578, 1.78, (1.54358, 55.7)),
        (-11.42, d12, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.56, None),
        (INF, 0.5, (1.5168, 64.2)),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8498057B2/embodiment-5")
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
