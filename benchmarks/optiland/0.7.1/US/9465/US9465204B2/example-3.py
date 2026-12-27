"""US9465204B2/example-3: zoom lens, 8 elements, 14.233 to 41.282 mm, f/3.64 to 5.74. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15
    1: (14.233, 3.64, 41.2, 17.971, 1.857, 7.634),
    2: (24.25, 4.518, None, 7.749, 5.158, 12.765),
    3: (41.282, 5.738, None, 0.7, 11.607, 15.367),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 6.6345e-05, -5.0207e-07, 2.1595e-09),
    4: (0.0, -2.26e-05, 0.0, 0.0),
    5: (0.0, -8.7714e-05, 0.0, 0.0),
    6: (0.0, 4.829e-06, -4.7938e-07, 2.6845e-09),
    7: (0.0, -3.2e-05, -3.6289e-07, -3e-09),
    8: (0.0, 7.2057e-05, -4.5933e-07, 0.0),
    14: (0.0, 2.8473e-05, 2.1654e-06, 0.0),
    15: (0.0, 5.6057e-05, 4.7498e-07, -1.1679e-08),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (26.756, 0.5, (1.804, 46.57)),  # 1
        (9.825, 3.87, None),
        (-59.361, 0.6, (1.53071, 55.69)),
        (20.071, 0.344, None),
        (12.459, 2.108, (1.63493, 23.9)),  # 5
        (33.129, d6, None),
        (11.351, 2.578, (1.8061, 40.88)),
        (-73.783, 1.0, None),
        (INF, 0.961, None),  # 9: stop
        (54.984, 0.519, (1.8, 29.84)),  # 10
        (6.363, 3.937, (1.497, 81.54)),
        (-18.99, 0.0, None),
        (INF, d13, None),
        (-38.199, 0.525, (1.53071, 55.69)),
        (13.061, d15, None),  # 15
        (72.188, 3.692, (1.762, 40.1)),
        (-35.038, 14.481, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9465204B2/example-3")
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
