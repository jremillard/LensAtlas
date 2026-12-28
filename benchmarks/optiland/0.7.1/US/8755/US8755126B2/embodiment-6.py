"""US8755126B2/embodiment-6: zoom lens, 24 elements, 9.3 to 651 mm, f/1.85 to 3.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 27

POSITIONS = {  # focal length, F-number, half field, d10, d15, d17, d26
    1: (9.3, 1.85, 30.6, 2.96, 91.94, 174.48, 3.0),
    2: (80.0, 1.85, 3.93, 139.03, 23.15, 82.58, 27.63),
    3: (651.0, 3.45, 0.48, 191.62, 29.46, 2.21, 49.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, 4.37115e-07, 1.06216e-10, -8.78096e-13, 1.67797e-15, -1.10768e-18),
    19: (-12.998, -4.39306e-07, 1.81695e-10, -8.89472e-14, 4.73968e-17, -1.13684e-20),
    25: (17.3345, -2.24032e-08, -1.62677e-10, -3.43521e-14, 9.97369e-17, -4.51601e-20),
}  # fmt: skip


def rows(d10, d15, d17, d26):
    """Surfaces 1 to 47: radius, thickness, (index, Abbe number)."""
    return [
        (7000.0, 6.0, (1.834, 37.2)),  # 1
        (364.04, 1.51, None),
        (350.866, 25.54, (1.43387, 95.1)),
        (-519.819, 25.35, None),
        (490.733, 17.92, (1.43387, 95.1)),  # 5
        (-855.009, 0.25, None),
        (205.35, 16.97, (1.43387, 95.1)),
        (543.579, 1.2, None),
        (197.656, 12.82, (1.497, 81.5)),
        (373.593, d10, None),  # 10
        (-1586.096, 2.2, (2.0033, 28.3)),
        (47.555, 10.91, None),
        (-68.039, 1.4, (1.883, 40.8)),
        (57.622, 7.73, (1.95906, 17.5)),
        (-163.533, d15, None),  # 15
        (-85.736, 1.7, (1.43875, 94.9)),
        (-3294.065, d17, None),
        (395.258, 10.66, (1.60311, 60.6)),
        (-132.287, 0.5, None),
        (85.476, 12.68, (1.59201, 67)),  # 20
        (-464.841, 0.2, None),
        (116.971, 2.5, (1.84666, 23.8)),
        (53.812, 15.49, (1.43875, 94.9)),
        (6560.382, 0.95, None),
        (308.808, 4.92, (1.60311, 60.6)),  # 25
        (-1604.987, d26, None),
        (INF, 0.85, None),  # 27: stop
        (235.25, 1.4, (1.883, 40.8)),
        (80.496, 3.57, (1.92286, 18.9)),
        (836.152, 5.34, None),  # 30
        (-84.028, 1.85, (1.816, 46.6)),
        (73.063, 0.19, None),
        (26.566, 2.68, (1.80809, 22.8)),
        (31.528, 5.9, None),
        (-115.361, 1.58, (1.883, 40.8)),  # 35
        (153.852, 31.99, None),
        (-258.335, 3.07, (1.834, 37.2)),
        (29.722, 8.36, (1.51742, 52.4)),
        (-38.281, 0.2, None),
        (157.674, 6.69, (1.43875, 94.9)),  # 40
        (-27.27, 2.5, (1.883, 40.8)),
        (-67.37, 1.18, None),
        (112.278, 6.9, (1.54814, 45.8)),
        (-37.696, 14.45, None),
        (INF, 33.0, (1.60859, 46.4)),  # 45
        (INF, 13.2, (1.51633, 64.2)),
        (INF, 11.38, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8755126B2/embodiment-6")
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
