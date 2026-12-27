"""US8023814B2/example-4: zoom lens, 18 elements, 14.502 to 135.304 mm, f/4 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d12, d14, d32, d34
    1: (14.5015, 4.00344, 39.8346, 0.6873, 2.7417, 18.4749, 9.4746, 2.801666),
    2: (44.3144, 5.40547, None, 22.4396, 3.0466, 8.8416, 27.602, 2.829176),
    3: (135.3042, 5.99782, None, 41.7186, 6.0472, 2.7452, 40.4546, 2.850195),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-0.910525, 2.71853e-05, -1.17499e-08, -8.46191e-10, 5.58176e-12, -1.05149e-14),
    13: (0.0, -3.9192e-05, 1.79159e-06, -3.13204e-08, 1.39427e-10, 2.21441e-12),
    14: (0.272517, -4.45295e-05, 2.19143e-06, -5.22877e-08, 5.16656e-10, -5.67168e-14),
    16: (0.0, -1.12941e-05, 1.40911e-07, -2.71164e-09, -7.19359e-11, -5.77241e-15),
    17: (0.0, 2.44934e-05, -3.84036e-08, 1.18226e-09, -1.10332e-10, 5.60567e-15),
    22: (0.0, 1.8182e-05, -5.77336e-08, 6.49279e-09, -6.93404e-11, 0.0),
}  # fmt: skip


def rows(d5, d12, d14, d32, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (92.1847, 1.5089, (1.84666, 23.8)),  # 1
        (50.5972, 7.1414, (1.497, 81.6)),
        (-966.4641, 0.15, None),
        (47.4152, 5.2193, (1.713, 53.9)),
        (147.109, d5, None),  # 5
        (76.0695, 0.1, (1.51358, 51.6)),
        (53.6859, 1.1, (1.883, 40.8)),
        (11.8933, 6.3089, None),
        (-20.0913, 0.8299, (1.883, 40.8)),
        (-51.3942, 0.8698, None),  # 10
        (31.4382, 3.3961, (1.94595, 18)),
        (-51.924, d12, None),
        (-19.6722, 1.2003, (1.8047, 41)),
        (130.0376, d14, None),
        (INF, 0.8451, None),  # 15: stop
        (23.6597, 3.086, (1.6935, 53.2)),
        (-55.5562, 2.5262, None),
        (15.0755, 3.2502, (1.713, 53.9)),
        (-200.6028, 0.8102, (2.00069, 25.5)),
        (15.26, 1.9152, None),  # 20
        (31.2838, 5.8951, (1.59201, 67)),
        (-20.3831, 0.8997, None),
        (88.6424, 2.9697, (1.80518, 25.5)),
        (-13.7543, 0.8, (1.83481, 42.7)),
        (16.6523, 2.3454, None),  # 25
        (23.285, 4.1895, (1.497, 81.6)),
        (-14.9904, 0.8, (1.83481, 42.7)),
        (-57.7381, 1.345, None),
        (-14.1572, 0.8, (1.72916, 54.7)),
        (-26.5994, 0.1211, None),  # 30
        (32.2174, 3.1604, (1.5168, 64.2)),
        (-82.248, d32, None),
        (INF, 4.2, (1.5168, 64.2)),
        (INF, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8023814B2/example-4")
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
