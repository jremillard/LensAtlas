"""US8488253B2/embodiment-2: zoom lens, 26 elements, 30 to 300 mm, f/2.8 to 3.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d17, d25, d28, d50
    1: (30.0, 2.8, 27.4, 1.72, 108.04, 6.05, 41.531424),
    2: (60.0, 2.8, 14.53, 48.61, 50.99, 16.21, 41.541248),
    3: (90.0, 2.8, 9.8, 68.64, 26.89, 20.28, 41.520679),
    4: (120.0, 2.8, 7.38, 80.39, 14.29, 21.13, 41.513756),
    5: (300.0, 3.53, 2.97, 106.8, 7.06, 1.95, 41.413049),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (-2.18399, -3.07579e-09, 2.4218e-13, -1.7692e-16, 7.9068e-20, -1.42366e-23),
    18: (69.8145, -2.76274e-07, -6.04505e-10, -8.6855e-13, 1.27664e-15, -2.8081e-18),
}  # fmt: skip


def rows(d17, d25, d28, d50):
    """Surfaces 1 to 50: radius, thickness, (index, Abbe number)."""
    return [
        (-650.81, 8.0, (1.51633, 64.1)),  # 1
        (-319.344, 24.19, None),
        (-328.288, 3.3, (1.7725, 49.6)),
        (157.776, 10.68, (1.80809, 22.8)),
        (993.077, 9.79, None),  # 5
        (-206.15, 3.2, (1.883, 40.8)),
        (-941.784, 6.56, None),
        (367.686, 14.61, (1.60311, 60.6)),
        (-198.164, 0.2, None),
        (248.955, 3.0, (2.00069, 25.5)),  # 10
        (120.008, 0.32, None),
        (121.24, 14.0, (1.43387, 95.1)),
        (-4296.582, 0.2, None),
        (149.314, 12.0, (1.43387, 95.1)),
        (-932.824, 0.2, None),  # 15
        (147.522, 9.62, (1.5924, 68.3)),
        (1515.868, d17, None),
        (219.701, 1.5, (1.816, 46.6)),
        (30.528, 9.87, None),
        (-50.291, 1.3, (1.618, 63.3)),  # 20
        (153.783, 0.15, None),
        (63.436, 8.5, (1.72047, 34.7)),
        (-47.429, 1.13, None),
        (-38.906, 1.3, (1.618, 63.3)),
        (-229.319, d25, None),  # 25
        (-79.137, 1.5, (1.788, 47.4)),
        (169.16, 4.0, (1.80809, 22.8)),
        (-419.524, d28, None),
        (INF, 2.0, None),  # 29: stop
        (266.917, 6.0, (1.62041, 60.3)),  # 30
        (-84.54, 0.2, None),
        (169.157, 5.0, (1.62041, 60.3)),
        (-226.121, 0.2, None),
        (133.617, 8.0, (1.497, 81.5)),
        (-69.585, 1.5, (2.00069, 25.5)),  # 35
        (1244.843, 0.15, None),
        (48.963, 7.0, (1.618, 63.3)),
        (554.491, 28.23, None),
        (473.327, 1.0, (1.90366, 31.3)),
        (41.037, 3.84, None),  # 40
        (50.158, 4.5, (1.92286, 18.9)),
        (-206.901, 11.71, None),
        (-44.189, 1.0, (2.0033, 28.3)),
        (59.859, 2.55, None),
        (-133.347, 3.5, (1.51633, 64.1)),  # 45
        (-55.998, 0.15, None),
        (95.351, 5.0, (1.51633, 64.1)),
        (-88.263, 5.01, None),
        (106.784, 4.5, (1.48749, 70.2)),
        (-98.105, d50, None),  # 50
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8488253B2/embodiment-2")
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
