"""US8441738B2/example-2: zoom lens, 30 elements, 10.26 to 118 mm, f/1.84 to 2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 34  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d20, d30, d33, d40, d47, d52
    1: (10.26, 1.84, 37.94, 5.0, 134.04, 2.16, 51.98, 1.0, 11.0),
    2: (19.14, 1.87, 22.69, 48.05, 70.34, 10.55, 53.93, 9.06, 13.24),
    3: (118.0, 2.05, 3.88, 124.74, 3.78, 3.56, 45.0, 14.6, 13.49),
}

ASPHERES = {  # surface: K, A4, A6, A8
    21: (-2097.99, 5.73584e-07, -9.60615e-10, 3.70176e-13),
    35: (-5.53086, 3.1589e-07, -2.20906e-10, -5.55704e-14),
}  # fmt: skip


def rows(d20, d30, d33, d40, d47, d52):
    """Surfaces 1 to 55: radius, thickness, (index, Abbe number)."""
    return [
        (194.411, 3.8, (1.7432, 49.3)),  # 1
        (89.267, 23.98, None),
        (706.895, 3.3, (1.6968, 55.5)),
        (144.405, 23.59, None),
        (-227.797, 3.2, (1.6516, 58.5)),  # 5
        (509.567, 0.2, None),
        (203.922, 11.28, (1.902, 25.1)),
        (-4622.15, 4.44, None),
        (-570.929, 5.54, (1.43387, 95.1)),
        (-312.702, 1.9, None),  # 10
        (10274.349, 20.39, (1.497, 81.5)),
        (-98.013, 3.6, (1.738, 32.3)),
        (-147.595, 18.04, None),
        (317.091, 3.8, (1.72342, 38)),
        (94.216, 16.86, (1.497, 81.5)),  # 15
        (-1657.865, 0.2, None),
        (146.199, 16.09, (1.43387, 95.1)),
        (-214.485, 0.2, None),
        (139.206, 5.52, (1.59282, 68.6)),
        (244.972, d20, None),  # 20
        (806.475, 2.0, (1.59282, 68.6)),
        (41.0, 0.5, (1.61937, 19.2)),
        (35.3, 10.37, None),
        (-59.789, 2.0, (1.59282, 68.6)),
        (110.752, 3.62, None),  # 25
        (-133.827, 2.7, (1.69895, 30.1)),
        (-102.475, 2.0, (1.497, 81.5)),
        (687.707, 0.2, None),
        (100.992, 4.6, (1.84666, 23.8)),
        (-909.118, d30, None),  # 30
        (-103.943, 1.7, (1.788, 47.4)),
        (241.176, 2.9, (1.84666, 23.9)),
        (-1088.364, d33, None),
        (INF, 1.5, None),  # 34: stop
        (81.024, 7.2, (1.66672, 48.3)),  # 35
        (-69.433, 2.0, (1.497, 81.5)),
        (39.997, 0.58, None),
        (41.04, 8.73, (1.497, 81.5)),
        (-105.935, 1.8, (1.804, 46.6)),
        (-237.888, d40, None),  # 40
        (2387.345, 5.68, (1.80809, 22.8)),
        (-66.2, 0.2, None),
        (-87.02, 2.0, (1.902, 25.1)),
        (51.021, 8.93, (1.497, 81.5)),
        (-118.51, 0.2, None),  # 45
        (254.59, 3.0, (1.80809, 22.8)),
        (-1553.707, d47, None),
        (65.418, 11.0, (1.497, 81.5)),
        (-55.197, 1.8, (1.902, 25.1)),
        (421.77, 0.2, None),  # 50
        (154.807, 6.69, (1.80809, 22.8)),
        (-91.413, d52, None),
        (INF, 50.0, (1.6968, 55.5)),
        (INF, 19.0, (1.51633, 64.1)),
        (INF, 9.99, None),  # 55
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8441738B2/example-2")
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
