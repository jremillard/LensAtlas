"""US10114201B2/example-1: zoom lens, 12 elements, 4.299 to 24.475 mm, f/1.65 to 3.43. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d9, d18, d20, d22
    1: (4.2988, 1.64736, 31.70005, 34.1722, 1.6117, 2.583, 5.428672),
    2: (10.5259, 2.37791, None, 9.8509, 6.4025, 5.4532, 5.428821),
    3: (24.4754, 3.42659, None, 0.3, 14.3322, 11.9459, 5.428947),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -5.54358e-05, -6.35007e-07, 1.51138e-08, -2.12751e-10, 0.0),
    11: (0.0, 6.10526e-05, -6.65229e-07, 1.4703e-08, -2.05051e-10, 0.0),
    19: (0.0, -1.05107e-03, 6.25946e-05, -2.24934e-06, 3.69404e-08, 0.0),
    20: (0.0, -1.25506e-03, 6.71008e-05, -2.70719e-06, 4.54076e-08, 1.0012e-10),
    21: (0.0, 7.90937e-05, -8.10335e-07, 1.05011e-07, -1.1984e-09, 0.0),
    22: (0.0, 1.46056e-04, -1.9484e-06, 1.33941e-07, -1.46093e-09, 0.0),
}  # fmt: skip


def rows(d9, d18, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (38.6827, 1.4, (1.7725, 49.6)),  # 1
        (13.0034, 5.6854, None),
        (61.5375, 0.8, (1.83481, 42.7)),
        (24.3609, 3.4586, None),
        (-45.7578, 0.85, (1.48749, 70.4)),  # 5
        (18.9126, 3.8283, (1.92286, 20.9)),
        (246.3047, 2.3403, None),
        (-20.9343, 0.75, (1.83481, 42.7)),
        (-53.8408, d9, None),
        (15.7596, 4.9081, (1.55352, 71.4)),  # 10
        (-32.1023, 1.7275, None),
        (INF, 1.1423, None),  # 12: stop
        (36.1728, 0.7, (1.834, 37.3)),
        (12.6231, 5.8093, (1.497, 81.6)),
        (-16.5087, 0.2, None),  # 15
        (22.0494, 3.5807, (1.59282, 68.6)),
        (-20.0167, 0.6, (1.834, 37.3)),
        (99.4693, d18, None),
        (49.0684, 0.8094, (1.684, 31.3)),
        (7.1221, d20, None),  # 20
        (22.4046, 3.1822, (1.81607, 24.1)),
        (-24.6144, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10114201B2/example-1")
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
