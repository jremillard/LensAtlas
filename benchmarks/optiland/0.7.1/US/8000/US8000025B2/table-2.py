"""US8000025B2/table-2: zoom lens, 12 elements, 4.303 to 47.479 mm, f/3.26 to 5.09. Optiland 0.7.1.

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
    1: (4.3028, 3.25644, 41.6709, 0.3128, 15.4915, 3.6304, 4.0336, 0.88476),
    2: (13.8628, 4.28046, None, 8.5714, 4.8361, 3.281, 8.9532, 0.87795),
    3: (47.4786, 5.09375, None, 18.1623, 1.24, 12.838, 2.8539, 0.87433),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    16: (-0.0853, -1.79943e-03, -1.98982e-04, 6.52382e-05, -2.7213e-05, 5.37007e-06, -5.53606e-07, 2.29509e-08),
    20: (0.0, -6.55021e-04, 6.29639e-05, -8.78772e-06, 2.06133e-07, 1.31011e-08, -4.97108e-10, -5.00067e-13),
    21: (0.0, -7.19117e-04, 8.06908e-05, -1.39557e-05, 7.59747e-07, -1.68506e-08, 1.71944e-10, -5.16658e-13),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (28.953, 0.75, (1.84666, 23.8)),  # 1
        (19.074, 0.01, (1.56732, 42.8)),
        (19.074, 2.847, (1.497, 81.6)),
        (102.599, 0.15, None),
        (19.755, 2.179, (1.72916, 54.7)),  # 5
        (63.585, d6, None),
        (41.656, 0.4, (1.883, 40.8)),
        (5.199, 2.92, None),
        (-29.778, 0.4, (1.7859, 43.9)),
        (12.492, 0.475, None),  # 10
        (10.24, 1.331, (1.94595, 18)),
        (46.298, d12, None),
        (INF, 0.3, None),  # 13: stop
        (4.304, 1.767, (1.497, 81.6)),
        (8241.759, 1.156, None),  # 15
        (8.558, 1.399, (1.80359, 40.8)),
        (46.554, 0.01, (1.56732, 42.8)),
        (46.554, 0.4, (1.84666, 23.8)),
        (5.326, d19, None),
        (11.655, 1.578, (1.51788, 70.1)),  # 20
        (-1903.051, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8000025B2/table-2")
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
