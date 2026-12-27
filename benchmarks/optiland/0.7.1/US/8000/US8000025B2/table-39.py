"""US8000025B2/table-39: zoom lens, 12 elements, 4.305 to 47.525 mm, f/3.28 to 5.09. Optiland
0.7.1.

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
    1: (4.3048, 3.27976, 42.1035, 0.3128, 15.4915, 3.6609, 4.0031, 0.888379),
    2: (13.8679, 4.31031, None, 8.5714, 4.8361, 3.3086, 8.9256, 0.885254),
    3: (47.5254, 5.08742, None, 18.1764, 1.1, 12.5531, 3.0725, 0.887974),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    16: (0.04934, -1.8053e-03, -2.1596e-04, 7.2618e-05, -2.85091e-05, 5.36254e-06, -5.29374e-07, 2.12136e-08),
    20: (0.0, -6.76168e-04, 6.14842e-05, -8.88672e-06, 2.02317e-07, 1.30872e-08, -4.92808e-10, 0.0),
    21: (0.0, -7.33588e-04, 7.8855e-05, -1.40407e-05, 7.58234e-07, -1.68517e-08, 1.72428e-10, 0.0),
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
        (8.567, 1.399, (1.80359, 40.8)),
        (48.96, 0.01, (1.56732, 42.8)),
        (48.96, 0.4, (1.84666, 23.8)),
        (5.342, d19, None),
        (11.726, 1.578, (1.51788, 70.1)),  # 20
        (-1903.051, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8000025B2/table-39")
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
