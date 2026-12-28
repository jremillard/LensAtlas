"""US8018659B2/example-4: zoom lens, 12 elements, 6.05 to 29.96 mm, f/3.06 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d7, d12, d13, d18, d20
    1: (6.05039, 3.0564, 36.4, 0.59926, 9.92449, 9.3694, 2.93279, 5.22433),
    2: (13.53414, 4.1881, 16.0, 5.32689, 5.19984, 5.00235, 7.34767, 5.17489),
    3: (29.95972, 5.9, 7.2, 9.1235, 1.40021, 1.19989, 14.82686, 1.49978),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0655, -1.8786e-05, -5.1022e-08, -2.0153e-08),
    6: (-0.0017, -3.1676e-05, -9.6311e-07, 2.1464e-08),
    7: (-0.0518, 4.6312e-05, 3.3508e-08, -3.3276e-08),
    9: (-0.9593, 1.3237e-04, 4.4415e-06, 2.0304e-07),
    14: (-0.6103, -9.4698e-05, 5.3709e-06, 2.2063e-08),
    15: (-0.2133, 7.8028e-05, 8.2038e-06, -7.1469e-08),
    19: (0.0476, -2.688e-04, 1.9804e-05, -7.9341e-07),
    21: (0.2918, 2.5142e-04, -3.6396e-05, 1.2752e-06),
}  # fmt: skip


def rows(d7, d12, d13, d18, d20):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (33.471, 1.0, (2.14352, 17.77)),  # 1
        (12.9962, 2.8, None),
        (INF, 10.8, (1.8061, 40.92)),
        (INF, 0.2, None),
        (19.2835, 2.8, (1.883, 40.76)),  # 5
        (-16.8921, 0.1, (1.63494, 23.22)),
        (-35.4351, d7, None),
        (75.9305, 0.5, (1.83481, 42.71)),
        (10.5861, 1.5, None),
        (-13.7278, 0.5, (1.8061, 40.92)),  # 10
        (13.0118, 1.4, (1.94595, 17.98)),
        (-115.5205, d12, None),
        (INF, d13, None),  # 13: stop
        (7.9132, 2.5, (1.83481, 42.71)),
        (-30.7581, 0.15, None),  # 15
        (9.7936, 1.6, (1.6968, 55.53)),
        (-102.6373, 0.5, (2.00069, 25.46)),
        (5.4145, d18, None),
        (10.1411, 1.6, (1.5254, 56.25)),
        (59.8729, d20, None),  # 20
        (-14.7089, 0.6, (2.14352, 17.77)),
        (33.2642, 2.2, (1.48749, 70.23)),
        (-7.5004, 0.6, None),
        (INF, 0.8, (1.51633, 64.14)),
        (INF, 0.8, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8018659B2/example-4")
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
