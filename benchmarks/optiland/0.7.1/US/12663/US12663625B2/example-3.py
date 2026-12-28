"""US12663625B2/example-3: zoom lens, 19 elements, 24.72 to 82.45 mm, f/2.88 to 2.91. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d28, d30, d33
    1: (24.72, 2.88, 38.82, 0.8, 21.61, 4.81, 1.34, 17.0, 14.27),
    2: (53.92, 2.89, 21.86, 19.01, 6.57, 1.88, 2.41, 15.93, 29.48),
    3: (82.45, 2.91, 14.7, 31.86, 2.39, 1.0, 1.33, 17.01, 37.13),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -1.53438e-06, -1.13111e-09, 1.92582e-11, -2.79764e-13, 8.44208e-16),
    20: (0.0, 7.37287e-06, 1.05231e-08, 1.68381e-12, -1.62659e-13, 4.08281e-16),
    27: (0.0, 4.07939e-06, -4.35164e-08, -1.70565e-10, 8.77481e-13, -1.05477e-15),
    28: (0.0, 2.95653e-05, -2.84201e-08, -2.18521e-10, 1.04036e-12, -1.39448e-15),
}  # fmt: skip


def rows(d5, d13, d22, d28, d30, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (152.533, 2.1, (1.85478, 24.8)),  # 1
        (76.488, 7.08, (1.72916, 54.7)),
        (437.436, 0.15, None),
        (64.426, 6.94, (1.59522, 67.7)),
        (320.856, d5, None),  # 5
        (118.74, 1.3, (1.883, 40.8)),
        (20.935, 7.01, None),
        (-153.37, 1.1, (1.59522, 67.7)),
        (23.941, 4.78, (1.85478, 24.8)),
        (172.857, 3.02, None),  # 10
        (-52.005, 4.25, (1.65412, 39.7)),
        (-18.51, 1.05, (1.76385, 48.5)),
        (-131.986, d13, None),
        (INF, 0.4, None),  # 14: stop
        (39.037, 3.19, (2.001, 29.1)),  # 15
        (161.719, 0.8, None),
        (41.765, 1.1, (1.883, 40.8)),
        (21.877, 7.16, (1.59522, 67.7)),
        (-97.732, 4.17, None),
        (-27.225, 1.05, (1.77047, 29.7)),  # 20
        (43.734, 4.04, (1.497, 81.5)),
        (-123.349, d22, None),
        (32.127, 7.1, (1.59522, 67.7)),
        (-78.95, 0.35, None),
        (32.419, 6.02, (1.59522, 67.7)),  # 25
        (-99.887, 0.15, None),
        (-3567.913, 1.7, (1.854, 40.4)),
        (119.308, d28, None),
        (58.951, 0.9, (1.804, 46.5)),
        (26.867, d30, None),  # 30
        (-82.113, 1.4, (1.6134, 44.3)),
        (39.149, 5.72, (2.0033, 28.3)),
        (604.811, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12663625B2/example-3")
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
