"""US8004772B2/table-5: zoom lens, 8 elements, 4.562 to 21.842 mm, f/2.92 to 6.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d19
    1: (4.5625, 2.91681, 43.7744, 13.9363, 2.4243, 3.5716, 0.420937),
    2: (10.3339, 4.41216, None, 2.2741, 4.3279, 6.9303, 0.408019),
    3: (21.8419, 6.27025, None, 0.2, 21.6993, 2.5455, 0.39128),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.72393, 8.21522e-04, 2.55266e-05, -3.88679e-06, 2.77924e-07, -9.47533e-09, 1.16437e-10),
    3: (-1.0, -2.24219e-04, 2.10672e-05, -2.55993e-06, 1.68943e-07, -5.44312e-09, 6.31627e-11),
    11: (-1.0, -1.79281e-03, -2.8224e-04, 1.33862e-05, 7.24137e-06, 0.0, 0.0),
    12: (-1.0, 8.20695e-04, -3.73734e-05, -4.11489e-07, 1.63224e-05, 0.0, 0.0),
    14: (-1.0, -1.43793e-03, 6.22989e-05, -3.57284e-06, 4.27742e-08, 1.29183e-09, 0.0),
    15: (-1.0, -1.03151e-03, -6.84282e-06, 2.21877e-06, -1.0248e-07, 1.11563e-09, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (91.716, 1.06, (1.85976, 40.6)),  # 1
        (5.025, 1.732, None),
        (8.105, 1.98, (1.99537, 20.7)),
        (15.413, d4, None),
        (4.679, 1.55, (1.80434, 40.8)),  # 5
        (20.06, 0.15, None),
        (17.381, 1.05, (1.72916, 54.7)),
        (-7.789, 0.01, (1.56732, 42.8)),
        (-7.789, 0.4, (1.76182, 26.6)),
        (5.544, 0.583, None),  # 10
        (9.607, 1.03, (1.6968, 55.5)),
        (24.771, 0.4, None),
        (INF, d13, None),  # 13: stop
        (143.863, 1.407, (1.68863, 52.8)),
        (-14.997, d15, None),  # 15
        (INF, 0.28, (1.5168, 64.2)),
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004772B2/table-5")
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
