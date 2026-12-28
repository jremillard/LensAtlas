"""US11768348B2/example-11: zoom lens, 26 elements, 10 to 799.97 mm, f/1.8 to 4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 31

POSITIONS = {  # focal length, F-number, half field, d14, d21, d28, d30
    1: (10.0, 1.8, 28.81, 2.7, 288.09, 4.1, 11.76),
    2: (89.73, 1.8, 3.51, 139.21, 114.84, 6.84, 45.76),
    3: (799.97, 4.2, 0.39, 176.67, 2.91, 6.84, 120.23),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-457.299, 9.54749e-07, -3.59161e-10, 1.80055e-13),
    22: (13.5216, -4.61173e-07, 4.52239e-13, -5.28204e-15),
}  # fmt: skip


def rows(d14, d21, d28, d30):
    """Surfaces 1 to 50: radius, thickness, (index, Abbe number)."""
    return [
        (790.57847, 6.0, (1.78, 35)),  # 1
        (286.92848, 6.50183, None),
        (383.28258, 9.74832, (1.43387, 95.1)),
        (748.63368, 0.2, None),
        (503.37189, 6.0, (1.75, 38.7)),  # 5
        (350.15087, 0.79177, None),
        (313.98012, 19.55003, (1.43387, 95.1)),
        (-4785.35686, 34.30338, None),
        (297.16324, 22.39834, (1.43387, 95.1)),
        (-2589.27209, 0.25, None),  # 10
        (273.04684, 20.24743, (1.43387, 95.1)),
        (19706.34491, 1.2, None),
        (197.86162, 12.35525, (1.496999, 81.54)),
        (356.57017, d14, None),
        (485.9416, 2.35, (1.882997, 40.76)),  # 15
        (52.73191, 8.46075, None),
        (-157.59273, 1.45, (1.816, 46.62)),
        (38.0899, 10.29119, (1.808095, 22.76)),
        (-193.4536, 3.78132, None),
        (-51.06655, 2.0, (1.696797, 55.53)),  # 20
        (671.69351, d21, None),
        (510.14056, 12.47239, (1.603112, 60.64)),
        (-104.04262, 1.29103, None),
        (178.756, 13.08137, (1.496999, 81.54)),
        (-142.39939, 5.7914, None),  # 25
        (-145.7779, 2.5, (1.78, 35)),
        (97.47668, 10.49747, (1.496999, 81.54)),
        (32141.35787, d28, None),
        (235.85666, 14.10652, (1.618, 63.33)),
        (-96.38872, d30, None),  # 30
        (INF, 4.90749, None),  # 31: stop
        (-72.13544, 1.8, (1.816, 46.62)),
        (60.43089, 5.13557, (1.808095, 22.76)),
        (-237.28216, 7.55722, None),
        (-28.78125, 1.49977, (1.816, 46.62)),  # 35
        (72.49578, 10.08032, (1.548141, 45.79)),
        (-28.55262, 16.01812, None),
        (194.31854, 9.07524, (1.531717, 48.84)),
        (-44.35136, 1.49161, None),
        (-104.49421, 1.5, (1.882997, 40.76)),  # 40
        (50.24421, 8.69548, (1.518229, 58.9)),
        (-42.76309, 0.49453, None),
        (151.55145, 6.51018, (1.496999, 81.54)),
        (-36.61436, 1.5, (1.882997, 40.76)),
        (-449.26887, 1.00055, None),  # 45
        (79.39231, 5.7326, (1.522494, 59.84)),
        (-95.94112, 10.0, None),
        (INF, 33.0, (1.60859, 46.44)),
        (INF, 13.2, (1.51633, 64.14)),
        (INF, 13.35, None),  # 50
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11768348B2/example-11")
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
