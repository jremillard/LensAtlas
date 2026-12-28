"""US9581794B2/table-1: zoom lens, 10 elements, 5.44 to 62.73 mm, f/2.9 to 6.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d18, d20, d22
    1: (5.44, 2.9, 40.54, 1.0, 21.08, 5.03, 4.94, 1.147998),
    2: (19.1, 4.26, 13.61, 12.08, 6.42, 8.09, 11.94, 1.149997),
    3: (62.73, 6.15, 4.17, 24.49, 1.42, 24.57, 11.68, 1.146676),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -3.61448e-03, 8.47569e-05, 2.71025e-06, -1.4672e-07, 1.72652e-09),
    8: (0.0, -4.60675e-03, 1.26269e-04, -7.63689e-07, -4.14066e-08, 0.0),
    17: (0.0, -4.60928e-05, -1.92458e-05, -5.34394e-05, 1.19607e-05, -9.45659e-07),
    18: (0.0, 9.93073e-04, -4.00682e-05, -4.48547e-05, 1.15048e-05, -1.03925e-06),
    19: (0.0, -4.55437e-05, -9.46827e-05, 3.61419e-06, -1.94645e-08, -1.20756e-09),
    20: (0.0, -1.42966e-07, -1.00837e-04, 4.60042e-06, -8.0725e-08, 1.82643e-10),
}  # fmt: skip


def rows(d4, d10, d18, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (25.54, 1.0, (2.001, 29.13)),  # 1
        (18.836, 0.25, None),
        (19.626, 3.9, (1.618, 63.39)),
        (-199.208, d4, None),
        (-51.485, 0.7, (1.83481, 42.72)),  # 5
        (6.892, 2.42, None),
        (10.121, 0.8, (1.54358, 55.71)),
        (5.958, 0.27, None),
        (13.561, 1.58, (1.94594, 17.98)),
        (44.529, d10, None),  # 10
        (INF, 0.6, None),  # 11: stop
        (7.966, 1.39, (1.72916, 54.67)),
        (17.087, 0.1, None),
        (5.946, 2.7, (1.618, 63.39)),
        (11.642, 0.63, (2.001, 29.13)),  # 15
        (3.909, 0.19, None),
        (4.3, 1.26, (1.54358, 55.71)),
        (29.697, d18, None),
        (53.076, 2.12, (1.54358, 55.71)),
        (-26.921, d20, None),  # 20
        (INF, 0.8, (1.5168, 64.2)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9581794B2/table-1")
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
