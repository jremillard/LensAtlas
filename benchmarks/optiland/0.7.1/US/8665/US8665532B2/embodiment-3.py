"""US8665532B2/embodiment-3: zoom lens, 11 elements, 5.181 to 38.939 mm, f/3.4 to 6.12. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d17, d19, d21
    1: (5.1815, 3.40302, 39.7253, 0.3, 14.4163, 5.5987, 1.9885, 0.596964),
    2: (14.2154, 4.33636, None, 7.2154, 4.2071, 6.7856, 5.7136, 0.562644),
    3: (38.9393, 6.12376, None, 14.5362, 0.6423, 16.3276, 2.7558, 0.482604),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, 7.50057e-05, -2.66662e-05, 6.89778e-06, -6.99029e-07, 3.29899e-08, -5.88238e-10),
    12: (1.21628, -1.04113e-03, 4.61226e-05, 2.66828e-06, -7.06023e-06, 1.78318e-06, -1.28262e-07),
    13: (0.0, 9.97876e-04, 2.29302e-05, 5.89349e-05, -2.25235e-05, 4.06752e-06, -2.5106e-07),
    18: (0.0, -4.76344e-04, 4.20634e-05, -4.94466e-06, 3.54004e-07, -1.83982e-08, 3.51067e-10),
    19: (0.0, -2.96228e-04, -2.32396e-05, 2.63333e-06, -1.45674e-07, -1.35053e-09, 1.23193e-10),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (17.326, 0.5, (2.00272, 19.3)),  # 1
        (11.7308, 0.01, (1.56732, 42.8)),
        (11.7308, 3.2082, (1.72342, 38)),
        (158.2828, d4, None),
        (87.3688, 0.3, (1.8047, 41)),  # 5
        (5.587, 2.6716, None),
        (-26.1012, 0.4, (1.72916, 54.7)),
        (18.9914, 0.15, None),
        (10.7987, 1.0279, (2.00272, 19.3)),
        (33.4411, d10, None),  # 10
        (INF, 0.625, None),  # 11: stop
        (5.5326, 1.8186, (1.51845, 70)),
        (-14.3449, 0.15, None),
        (5.141, 1.9932, (1.6727, 32.2)),
        (-21.1476, 0.01, (1.56732, 42.8)),  # 15
        (-21.1476, 0.3, (1.84666, 23.8)),
        (3.5378, d17, None),
        (10.6239, 1.9857, (1.52996, 55.8)),
        (-100.0, d19, None),
        (INF, 0.78, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8665532B2/embodiment-3")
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
