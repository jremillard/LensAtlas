"""US9235037B2/example-1: zoom lens, 8 elements, 12.24 to 41.18 mm, f/3.63 to 5.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (12.24, 3.631, 45.6, 21.61, 2.077, 6.431),
    2: (22.45, 4.559, 26.05, 8.889, 6.221, 10.331),
    3: (41.18, 5.743, 14.85, 1.55, 13.4, 15.168),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 6.3095e-05, -5.163e-06, 8.5489e-08, -5.2838e-10, 8.2e-13),
    4: (0.0, -8.5006e-05, 2.3032e-06, -8.0995e-08, 5.8944e-10, 9.6444e-13),
    5: (0.0, -1.655e-04, 5.3129e-06, -6.3757e-08, 5.8933e-11, 1.7278e-13),
    6: (0.0, -8.5352e-05, -1.2738e-06, 1.0586e-07, -1.6152e-09, 5.4327e-12),
    8: (0.0, -5.4003e-05, -1.116e-06, 4.8916e-08, -1.2686e-09, 0.0),
    9: (0.0, 8.5204e-05, -7.2046e-07, 2.3364e-08, -9.2428e-10, 0.0),
    12: (0.0, -3.9591e-05, 3.1189e-07, -8.0865e-09, -2.2218e-10, 0.0),
    13: (0.0, 1.4055e-03, -6.9765e-05, 2.0005e-06, -2.4498e-08, 0.0),
    14: (0.0, 1.512e-03, -6.6186e-05, 1.7698e-06, -2.0638e-08, 0.0),
    15: (0.0, -1.0033e-05, 1.0004e-06, -3.4917e-09, -3.8383e-11, 2.4084e-13),
    16: (0.0, 9.4025e-06, -1.9232e-07, 1.6315e-08, -1.7709e-10, 6.0101e-13),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (32.952, 0.8, (1.83481, 42.71)),  # 1
        (10.155, 4.717, None),
        (-70.369, 0.7, (1.53071, 55.69)),
        (17.346, 0.2, None),
        (16.108, 2.28, (1.63493, 23.9)),  # 5
        (94.815, d6, None),
        (INF, 0.0, None),  # 7: stop
        (11.597, 2.704, (1.72903, 54.04)),
        (-48.854, 2.371, None),
        (37.526, 0.4, (1.91082, 35.25)),  # 10
        (7.5, 3.8, (1.497, 81.54)),
        (-17.919, d12, None),
        (-28.586, 0.655, (1.53071, 55.69)),
        (15.539, d14, None),
        (482.827, 4.441, (1.53071, 55.69)),  # 15
        (-19.757, 14.397, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9235037B2/example-1")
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
