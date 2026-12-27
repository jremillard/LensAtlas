"""US9684154B2/example-2: zoom lens, 17 elements, 10.3 to 97 mm, f/4.13 to 5.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d25, d30
    1: (10.3, 4.12898, 39.34094, 2.0, 26.10451, 2.34607, 7.92894, 13.549651),
    2: (20.0, 4.96138, None, 11.6689, 13.02302, 4.05509, 6.21994, 19.901655),
    3: (50.0, 5.51068, None, 30.95696, 4.99096, 5.18708, 5.08793, 26.27758),
    4: (97.0, 5.79408, None, 41.68937, 2.0, 2.50149, 7.77351, 31.335362),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.0544, -7.24873e-05, -1.38772e-06, 3.49795e-08, -9.90184e-10),
    23: (-6.031, -2.134e-04, 3.25281e-06, -4.07563e-08, 2.36604e-10),
    26: (-16.0179, 1.31767e-05, 1.09725e-06, -1.09512e-08, 4.8175e-10),
}  # fmt: skip


def rows(d5, d13, d22, d25, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (149.4765, 1.4, (1.95, 29.37)),  # 1
        (38.6411, 6.6, (1.49782, 82.57)),
        (-351.6316, 0.1, None),
        (41.775, 4.6, (1.883, 40.66)),
        (328.2384, d5, None),  # 5
        (72.4891, 1.0, (1.8061, 40.97)),
        (7.7391, 5.85, None),
        (-13.9505, 1.0, (1.883, 40.66)),
        (-103.9877, 0.1, None),
        (40.8028, 3.4, (1.80809, 22.74)),  # 10
        (-18.8169, 0.6, None),
        (-13.4665, 1.0, (1.883, 40.66)),
        (-18.2363, d13, None),
        (INF, 1.4, None),  # 14: stop
        (28.0065, 1.5, (2.00069, 25.46)),  # 15
        (17.4484, 2.9, (1.49782, 82.57)),
        (-29.2004, 2.0, None),
        (28.1447, 1.6, (1.79504, 28.69)),
        (53.0274, 0.1, None),
        (27.5255, 4.2, (1.49782, 82.57)),  # 20
        (-13.9702, 2.18, (2.00069, 25.46)),
        (-20.5898, d22, None),
        (-13.2794, 1.0, (1.8061, 40.97)),
        (24.23, 3.5, (1.72825, 28.38)),
        (-18.1038, d25, None),  # 25
        (47.818, 1.65, (1.58313, 59.42)),
        (100.8528, 0.2, None),
        (38.0626, 3.8, (1.5168, 63.88)),
        (-8.1478, 1.0, (1.954, 33.46)),
        (-52.2418, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9684154B2/example-2")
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
