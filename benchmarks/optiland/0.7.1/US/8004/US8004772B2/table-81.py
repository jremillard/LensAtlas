"""US8004772B2/table-81: zoom lens, 8 elements, 4.576 to 21.74 mm, f/2.91 to 6.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d19
    1: (4.5762, 2.90973, 43.6578, 13.7226, 2.4223, 3.7921, 0.408884),
    2: (10.2956, 4.76492, None, 4.3, 9.4455, 3.2538, 0.360257),
    3: (21.7403, 6.12812, None, 0.2, 21.9297, 2.5954, 0.366695),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -5.16032e-06, 1.36006e-06, -2.35032e-08, 9.64467e-12, 0.0, 0.0),
    2: (-1.54603, 8.6631e-04, 1.05013e-05, -3.56556e-06, 2.87567e-07, -9.59572e-09, 1.13274e-10),
    3: (0.0, 5.82564e-05, 1.23467e-05, -2.44842e-06, 1.70937e-07, -5.28376e-09, 6.04276e-11),
    5: (0.0, -6.59982e-04, -1.07316e-05, -7.67478e-06, 2.20031e-06, -3.14693e-07, 1.7116e-08),
    14: (0.0, 3.98783e-04, -4.87903e-05, 2.32347e-06, 4.49831e-08, -3.64603e-09, 0.0),
    15: (0.0, 6.66651e-04, -6.35825e-05, 3.80613e-06, -2.17291e-08, -2.43698e-09, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (140.23, 1.06, (1.89816, 34.5)),  # 1
        (5.453, 1.732, None),
        (9.427, 1.98, (2.13854, 17.8)),
        (17.36, d4, None),
        (4.991, 1.55, (1.80434, 40.8)),  # 5
        (117.925, 0.15, None),
        (12.942, 1.05, (1.72916, 54.7)),
        (-13.728, 0.01, (1.56732, 42.8)),
        (-13.728, 0.4, (1.76182, 26.6)),
        (3.748, 0.583, None),  # 10
        (20.433, 1.03, (1.6968, 55.5)),
        (-21.489, 0.4, None),
        (INF, d13, None),  # 13: stop
        (-116.084, 1.407, (1.68863, 52.8)),
        (-12.269, d15, None),  # 15
        (INF, 0.28, (1.5168, 64.2)),
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004772B2/table-81")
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
