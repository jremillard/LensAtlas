"""US8018659B2/example-15: zoom lens, 14 elements, 6.053 to 29.958 mm, f/4.04 to 6.03. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d9, d14, d17, d22, d24
    1: (6.05277, 4.0425, 38.4, 0.59649, 8.84912, 7.14286, 3.54736, 5.34215),
    2: (13.5339, 4.5176, 16.0, 5.36101, 4.0968, 4.6441, 4.87106, 6.51258),
    3: (29.95828, 6.0291, 7.2, 8.15085, 1.29474, 0.69974, 13.83328, 1.49937),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.3198, 7.0812e-05, -3.7266e-06, 5.5289e-08),
    6: (0.0895, -1.2037e-04, 9.9952e-06, -2.5704e-07),
    7: (-0.06, 9.3083e-06, -8.5596e-07, -1.1449e-08),
    12: (-0.318, 1.0698e-03, -1.4595e-04, 7.019e-06),
    13: (-1.0, 2e-04, 0.0, 0.0),
    14: (2.4959, 7.8292e-04, -1.1366e-04, 6.5409e-06),
    18: (-0.5894, 7.7905e-05, 1.1782e-05, -2.0278e-07),
    19: (-0.7348, 2.8188e-04, 9.8333e-06, -1.0652e-07),
    23: (-0.6984, -1.3174e-05, 9.8051e-06, -2.7387e-07),
}  # fmt: skip


def rows(d9, d14, d17, d22, d24):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (26.8861, 1.0, (2.14352, 17.77)),  # 1
        (10.4019, 2.0, None),
        (INF, 9.8, (2.14352, 17.77)),
        (INF, 0.2, None),
        (43.1266, 0.1, (1.63494, 23.22)),  # 5
        (23.3838, 2.4, (1.8061, 40.92)),
        (-29.3975, 0.15, None),
        (19.1461, 1.8, (1.8061, 40.92)),
        (-118.3339, d9, None),
        (-33.0995, 0.5, (1.816, 46.62)),  # 10
        (11.0007, 0.9, None),
        (-14.1728, 0.6, (1.6935, 53.21)),
        (8.6979, 0.5, (1.73, 16.5)),
        (41.5907, d14, None),
        (INF, 0.7, None),  # 15: stop
        (23.2704, 1.0, (1.58913, 61.14)),
        (-39.5668, d17, None),
        (9.3228, 2.5, (1.83481, 42.71)),
        (-35.2849, 0.15, None),
        (16.5137, 1.6, (1.6968, 55.53)),  # 20
        (-18.9795, 0.5, (2.00069, 25.46)),
        (7.8715, d22, None),
        (11.9382, 1.6, (1.5254, 56.25)),
        (-81.9589, d24, None),
        (-7.8192, 0.6, (2.14352, 17.77)),  # 25
        (-15.1015, 2.0, (1.51633, 64.14)),
        (-7.1048, 0.6, None),
        (INF, 0.8, (1.51633, 64.14)),
        (INF, 0.8002, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8018659B2/example-15")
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
