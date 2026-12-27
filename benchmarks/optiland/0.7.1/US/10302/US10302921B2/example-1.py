"""US10302921B2/example-1: zoom lens, 21 elements, 9.14 to 168.681 mm, f/2.91 to 4.63. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d12, d13, d25, d29, d35
    1: (9.1401, 2.91353, 41.1636, 0.8772, 41.4217, 25.723, 1.4, 2.6253, 0.713833),
    2: (39.1047, 4.3229, None, 27.3614, 12.5974, 13.9366, 7.0507, 11.1011, 0.679113),
    3: (168.6806, 4.63206, None, 51.9806, 1.5, 2.0, 3.9102, 12.6566, 0.671141),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (3.51523, 9.50609e-05, -1.19316e-06, 1.02224e-08, -2.26985e-11, 0.0),
    10: (0.0, 6.80001e-05, -1.23885e-06, 1.06516e-08, -3.2077e-11, 0.0),
    14: (0.836518, -4.21007e-05, 7.09284e-08, -6.19453e-09, 5.96586e-11, -4.68713e-13),
    15: (0.0, -1.45079e-05, 3.76423e-07, -4.65945e-09, 4.02785e-11, 0.0),
    24: (0.0, -8.67409e-05, -6.8032e-07, 2.20681e-08, -4.09626e-10, 0.0),
    25: (0.0, -6.76312e-05, -8.32658e-07, 2.65808e-08, -4.37836e-10, 0.0),
    26: (0.0, 2.07523e-05, -3.49617e-07, 1.56939e-08, -1.68224e-10, 0.0),
    30: (0.0, 1.07094e-05, 1.16689e-07, -7.07962e-10, 2.28709e-12, 0.0),
}  # fmt: skip


def rows(d6, d12, d13, d25, d29, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (91.824, 1.5, (1.90366, 31.3)),  # 1
        (49.8655, 0.005, (1.56732, 42.8)),
        (49.8655, 7.05, (1.59282, 68.6)),
        (3000.0, 0.15, None),
        (50.3677, 4.62, (1.59282, 68.6)),  # 5
        (240.88, d6, None),
        (386.9769, 1.0476, (1.95375, 32.3)),
        (15.7808, 7.36, None),
        (-27.106, 1.2, (1.80525, 40.9)),
        (51.6837, 0.33, None),  # 10
        (35.3366, 3.59, (1.94595, 18)),
        (-91.2689, d12, None),
        (INF, d13, None),  # 13: stop
        (14.094, 4.6, (1.77182, 49.6)),
        (174.5151, 0.5, None),  # 15
        (16.3423, 5.12, (1.497, 81.6)),
        (-13.481, 0.005, (1.56732, 42.8)),
        (-13.481, 0.5, (1.883, 40.8)),
        (11.1441, 2.57, None),
        (18.1467, 4.06, (1.55024, 75.6)),  # 20
        (-13.122, 0.005, (1.56732, 42.8)),
        (-13.122, 0.5, (1.69895, 30)),
        (-30.1756, 1.54, None),
        (34.1615, 1.76, (1.6882, 31.1)),
        (149.699, d25, None),  # 25
        (104.0648, 3.33, (1.6882, 31.1)),
        (-12.5312, 0.005, (1.56732, 42.8)),
        (-12.5312, 0.5, (1.8042, 46.5)),
        (14.9147, d29, None),
        (27.1679, 6.85, (1.80525, 40.9)),  # 30
        (-18.3077, 0.005, (1.56732, 42.8)),
        (-18.3077, 0.8, (1.92119, 24)),
        (-81.7079, 7.67, None),
        (INF, 2.3, (1.5168, 64.2)),
        (INF, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10302921B2/example-1")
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
