"""US10018814B2/example-7: zoom lens, 13 elements, 16.48 to 58.2 mm, f/2.85 to 3.99. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d9, d18, d20, d24
    1: (16.48, 2.85, 40.8, 0.8, 17.218, 3.824, 6.968, 13.112),
    2: (34.25, 3.89, None, 13.732, 4.344, 3.0, 7.494, 24.6),
    3: (58.2, 3.99, None, 25.0, 0.8, 8.436, 1.4, 39.181),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.02893e-05, 1.52864e-07, 2.23393e-11, -1.0598e-11),
    7: (0.0, -5.2186e-05, 2.50219e-07, -1.77796e-09, 0.0),
    10: (0.0, -8.87905e-06, -4.22167e-08, 4.77859e-11, 1.70976e-13),
    16: (0.0, -4.52195e-05, -6.85752e-08, 7.76036e-10, -8.98336e-12),
    22: (0.0, -3.30586e-06, 5.77655e-09, -7.26907e-10, 1.01636e-11),
}  # fmt: skip


def rows(d3, d9, d18, d20, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (43.79676, 1.5, (1.94594, 18)),  # 1
        (35.71919, 8.259, (1.72916, 54.6)),
        (168.44179, d3, None),
        (76.58634, 1.0, (1.83481, 42.7)),
        (11.93768, 8.172, None),  # 5
        (-54.31728, 1.0, (1.72903, 54)),
        (44.956, 2.01, None),
        (38.5034, 1.96, (1.94594, 18)),
        (296.58796, d9, None),
        (49.99513, 2.935, (1.72903, 54)),  # 10
        (-182.58975, 1.8, None),
        (INF, 1.5, None),  # 12: stop
        (16.31284, 5.4, (1.49782, 82.6)),
        (1195.9454, 1.0, (1.79504, 28.7)),
        (24.50722, 1.6, None),  # 15
        (125.06202, 1.163, (1.61881, 63.9)),
        (16.61859, 5.607, (1.49782, 82.6)),
        (-16.44266, d18, None),
        (26.2603, 1.95, (1.49782, 82.6)),
        (77.0745, d20, None),  # 20
        (-278.32369, 1.0, (1.72903, 54)),
        (23.32173, 2.4, None),
        (28.41583, 5.0, (1.49782, 82.6)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10018814B2/example-7")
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
