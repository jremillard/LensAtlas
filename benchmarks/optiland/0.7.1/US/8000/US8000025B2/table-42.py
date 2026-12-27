"""US8000025B2/table-42: zoom lens, 12 elements, 4.307 to 47.436 mm, f/3.3 to 5.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23
    1: (4.3066, 3.30024, 42.3363, 0.3224, 15.7053, 3.7902, 3.8772, 0.878649),
    2: (13.8459, 4.29885, None, 8.9809, 4.8375, 3.4857, 8.6283, 0.872909),
    3: (47.4361, 5.09193, None, 18.8488, 1.0, 12.4922, 2.8833, 0.873549),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    16: (0.178419, -1.74423e-03, -2.43524e-04, 8.84289e-05, -3.13851e-05, 5.33759e-06, -4.60617e-07, 1.56777e-08),
    20: (0.0, -7.66562e-04, 7.82061e-05, -9.4741e-06, 1.69202e-07, 1.30492e-08, -4.30772e-10, 0.0),
    21: (0.0, -8.32096e-04, 9.10521e-05, -1.41343e-05, 7.49749e-07, -2.21508e-08, 4.12406e-10, 0.0),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (30.048, 0.75, (1.84666, 23.8)),  # 1
        (19.791, 0.01, (1.56732, 42.8)),
        (19.791, 2.87, (1.497, 81.6)),
        (110.531, 0.15, None),
        (20.533, 2.172, (1.72916, 54.7)),  # 5
        (66.954, d6, None),
        (42.41, 0.4, (1.883, 40.8)),
        (5.232, 2.92, None),
        (-26.606, 0.4, (1.72916, 54.7)),
        (11.774, 0.414, None),  # 10
        (9.85, 1.525, (1.92286, 20.9)),
        (49.899, d12, None),
        (INF, 0.3, None),  # 13: stop
        (4.341, 1.715, (1.497, 81.6)),
        (8241.759, 1.156, None),  # 15
        (8.133, 1.399, (1.80359, 40.8)),
        (29.643, 0.01, (1.56732, 42.8)),
        (29.643, 0.4, (1.84666, 23.8)),
        (5.132, d19, None),
        (11.586, 1.578, (1.51835, 70.3)),  # 20
        (-1903.051, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8000025B2/table-42")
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
