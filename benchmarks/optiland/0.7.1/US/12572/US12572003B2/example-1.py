"""US12572003B2/example-1: zoom lens, 27 elements, 25 to 500 mm, f/2.9 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d15, d24, d27
    1: (25.0, 2.9, 12.41, 8.95, 76.04, 21.7),
    2: (111.8, 2.9, 2.82, 68.36, 11.02, 27.31),
    3: (500.0, 5.0, 0.63, 93.17, 11.57, 1.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    30: (0.0, 7.16035e-07, -3.49782e-10, -1.8584e-12, 1.52258e-15),
}  # fmt: skip


def rows(d15, d24, d27):
    """Surfaces 1 to 50: radius, thickness, (index, Abbe number)."""
    return [
        (149.055, 10.71, (1.48749, 70.2)),  # 1
        (-16894.196, 0.19, None),
        (282.981, 4.0, (1.6968, 55.5)),
        (92.069, 12.11, (1.43875, 94.9)),
        (407.576, 0.14, None),  # 5
        (183.529, 4.7, (1.43387, 95.1)),
        (329.164, 17.08, None),
        (178.056, 10.07, (1.43875, 94.9)),
        (-327.739, 1.4, (1.755, 52.3)),
        (328.276, 0.15, None),  # 10
        (155.233, 8.36, (1.43875, 94.9)),
        (-837.452, 1.4, (1.64, 60.1)),
        (318.431, 2.19, None),
        (149.307, 9.34, (1.59522, 67.7)),
        (14023.753, d15, None),  # 15
        (102.708, 0.9, (1.75106, 43.1)),
        (22.063, 4.08, None),
        (-892.708, 5.35, (1.738, 32.3)),
        (-19.085, 0.8, (1.6993, 51.1)),
        (44.172, 0.5, None),  # 20
        (29.227, 3.07, (1.673, 38.3)),
        (185.97, 1.96, None),
        (-37.284, 0.8, (1.59522, 67.7)),
        (-140.963, d24, None),
        (-43.847, 0.8, (1.717, 47.9)),  # 25
        (39.59, 2.52, (1.84666, 23.8)),
        (200.341, d27, None),
        (INF, 0.5, None),  # 28: stop
        (57.569, 7.4, (1.59522, 67.7)),
        (-47.593, 0.09, None),  # 30
        (55.727, 3.73, (1.43875, 94.7)),
        (-5550.259, 0.11, None),
        (105.24, 6.21, (1.43875, 94.7)),
        (-30.625, 0.9, (1.8061, 40.9)),
        (119.218, 34.39, None),  # 35
        (62.288, 2.84, (1.43875, 94.7)),
        (-329.012, 0.18, None),
        (107.801, 3.58, (1.43875, 94.7)),
        (-50.112, 6.62, None),
        (-234.311, 0.8, (1.6516, 58.5)),  # 40
        (12.128, 3.87, (1.60342, 38)),
        (18.638, 0.84, None),
        (17.657, 4.06, (1.56732, 42.8)),
        (-368.192, 1.57, None),
        (44.805, 3.6, (1.54072, 47.2)),  # 45
        (-24.93, 0.8, (1.85026, 32.3)),
        (77.632, 5.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.5168, 64.2)),
        (INF, 7.4, None),  # 50
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12572003B2/example-1")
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
