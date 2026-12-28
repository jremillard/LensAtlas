"""US8878911B2/embodiment-1: zoom lens, 23 elements, 4 to 20 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 31

POSITIONS = {  # focal length, F-number, half field, d19, d27, d30, d49
    1: (4.0, 2.8, 36.87, 0.93, 26.28, 1.3, 4.9977),
    2: (8.0, 2.8, 20.56, 12.88, 12.55, 3.08, 4.99688),
    3: (12.0, 2.8, 14.04, 17.97, 7.42, 3.11, 5.010599),
    4: (16.0, 2.8, 10.62, 20.92, 5.27, 2.32, 5.002677),
    5: (20.0, 2.8, 8.53, 22.85, 4.56, 1.1, 5.009973),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (10.7042, 5.17206e-06, -7.92727e-09, -1.4171e-12, -7.07556e-15, 5.64853e-18),
    10: (3.2431, 2.28446e-06, -1.00527e-09, 8.75699e-13, -1.56762e-14, -6.00437e-17),
}  # fmt: skip


def rows(d19, d27, d30, d49):
    """Surfaces 1 to 49: radius, thickness, (index, Abbe number)."""
    return [
        (80.506, 1.5, (1.883, 40.8)),  # 1
        (21.15, 10.85, None),
        (-34.304, 1.2, (1.816, 46.6)),
        (37447.662, 6.06, None),
        (57.379, 3.36, (1.84666, 23.8)),  # 5
        (404.429, 1.5, None),
        (INF, 5.0, (1.51633, 64.1)),
        (INF, 33.0, None),
        (38.183, 5.2, (1.60311, 60.6)),
        (2632.058, 3.0, None),  # 10
        (INF, 28.0, (1.51633, 64.1)),
        (INF, 3.0, None),
        (-403.791, 1.0, (1.72047, 34.7)),
        (23.364, 4.52, (1.497, 81.5)),
        (-93.077, 0.15, None),  # 15
        (64.993, 2.13, (1.5924, 68.3)),
        (-1669.583, 0.15, None),
        (24.245, 2.67, (1.60311, 60.6)),
        (60.818, d19, None),
        (38.987, 0.7, (1.883, 40.8)),  # 20
        (10.361, 1.65, None),
        (-21.257, 0.7, (1.816, 46.6)),
        (34.729, 0.79, None),
        (22.961, 2.32, (1.78472, 25.7)),
        (-30.385, 0.52, None),  # 25
        (-14.616, 0.7, (1.64, 60.1)),
        (-27.59, d27, None),
        (-22.647, 0.7, (1.72916, 54.7)),
        (50.839, 1.69, (1.80809, 22.8)),
        (-483.342, d30, None),  # 30
        (INF, 1.4, None),  # 31: stop
        (247.707, 2.41, (1.58913, 61.1)),
        (-29.176, 0.15, None),
        (74.274, 0.7, (1.83481, 42.7)),
        (15.125, 3.77, (1.50137, 56.4)),  # 35
        (-70.116, 0.15, None),
        (21.633, 3.61, (1.50137, 56.4)),
        (-41.222, 0.7, (1.83481, 42.7)),
        (142.245, 0.15, None),
        (18.007, 3.65, (1.58913, 61.1)),  # 40
        (7411.952, 10.0, None),
        (60.321, 0.7, (1.883, 40.8)),
        (9.331, 3.26, (1.497, 81.5)),
        (-53.604, 0.29, None),
        (28.628, 1.73, (1.50137, 56.4)),  # 45
        (-799.808, 5.0, None),
        (INF, 21.0, (1.70154, 41.2)),
        (INF, 6.75, (1.51633, 64.1)),
        (INF, d49, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8878911B2/embodiment-1")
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
