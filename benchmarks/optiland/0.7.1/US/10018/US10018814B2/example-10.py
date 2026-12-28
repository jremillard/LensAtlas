"""US10018814B2/example-10: zoom lens, 16 elements, 16.48 to 58.2 mm, f/2.88 to 4.12. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d18, d20, d28, d30
    1: (16.48, 2.88, 40.8, 1.0, 18.828, 3.0, 2.518, 2.858, 13.035),
    2: (34.61, 4.0, None, 12.229, 5.162, 6.584, 6.412, 13.885, 13.326),
    3: (58.2, 4.12, None, 24.863, 0.8, 7.754, 13.599, 10.268, 20.633),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.94676e-05, 3.71757e-07, -1.44242e-09, -1.29921e-11),
    7: (0.0, -6.8791e-05, 4.47896e-07, -3.21751e-09, 0.0),
    10: (0.0, -2.34156e-05, -1.78545e-08, 2.23796e-10, -2.47091e-12),
    16: (0.0, 2.60151e-05, 1.85464e-08, 4.45711e-10, -2.73163e-12),
    21: (0.0, -5.37696e-05, -4.53146e-07, 5.81104e-09, -3.49284e-11),
    22: (0.0, -6.0716e-05, -5.1019e-07, 8.74421e-09, -5.59878e-11),
    24: (0.0, -3.13598e-06, 3.51177e-08, -2.23705e-09, 1.68047e-11),
}  # fmt: skip


def rows(d3, d9, d18, d20, d28, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (49.78243, 1.5, (1.94594, 18)),  # 1
        (35.86372, 7.402, (1.804, 46.6)),
        (189.18021, d3, None),
        (65.76146, 1.0, (1.804, 46.6)),
        (11.29701, 9.472, None),  # 5
        (-33.17281, 1.0, (1.72903, 54)),
        (76.054, 0.811, None),
        (77.87737, 2.053, (1.94594, 18)),
        (-132.46424, d9, None),
        (47.23987, 3.2, (1.72903, 54)),  # 10
        (-56.29315, 1.8, None),
        (INF, 1.5, None),  # 12: stop
        (27.78078, 3.6, (1.48749, 70.3)),
        (56.24176, 1.0, (1.78472, 25.6)),
        (27.11197, 1.2, None),  # 15
        (53.80018, 2.71, (1.72903, 54)),
        (13.92675, 5.537, (1.49782, 82.6)),
        (-25.09848, d18, None),
        (45.339, 1.837, (1.49782, 82.6)),
        (1599.9608, d20, None),  # 20
        (45.65101, 2.532, (1.55332, 71.7)),
        (-1447.1091, 1.5, None),
        (-452.24207, 1.0, (1.8208, 42.7)),
        (20.22114, 2.4, None),
        (28.39789, 2.688, (1.59319, 67.9)),  # 25
        (71.9235, 4.215, None),
        (27.166, 4.2, (1.48749, 70.3)),
        (-4665.165, d28, None),
        (-38.79932, 0.9, (1.71736, 29.6)),
        (-56.54936, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10018814B2/example-10")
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
