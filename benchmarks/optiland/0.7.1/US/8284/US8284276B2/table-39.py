"""US8284276B2/table-39: zoom lens, 12 elements, 4.3 to 47.458 mm, f/3.26 to 5.06. Optiland 0.7.1.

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
    1: (4.2998, 3.26307, 42.8635, 0.305, 15.2547, 3.9267, 3.8829, 0.873642),
    2: (13.8577, 4.22605, None, 9.0407, 5.0015, 3.703, 8.5661, 0.868065),
    3: (47.4583, 5.06442, None, 18.2431, 1.24, 12.8393, 2.8474, 0.866849),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    14: (0.0, -4.87214e-04, -3.67232e-05, 1.22587e-05, -2.94245e-06, 3.29255e-07, -9.71641e-09, -7.68082e-10),
    18: (0.0, -1.16235e-03, -7.02341e-05, 8.26548e-07, -1.03094e-06, 2.73287e-07, -5.65024e-08, 5.26646e-09),
    20: (0.0, -5.35774e-04, 3.02823e-05, -9.38385e-06, 5.44017e-07, 4.39358e-09, -1.4136e-09, 2.98041e-11),
    21: (0.0, -6.64748e-04, 3.66417e-05, -1.31889e-05, 1.02733e-06, -2.21503e-08, -8.57851e-10, 3.13948e-11),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (29.296, 0.75, (1.84666, 23.8)),  # 1
        (19.189, 0.01, (1.56732, 42.8)),
        (19.189, 2.857, (1.497, 81.6)),
        (108.033, 0.15, None),
        (20.453, 2.176, (1.72916, 54.7)),  # 5
        (72.919, d6, None),
        (51.45, 0.4, (1.883, 40.8)),
        (5.225, 2.88, None),
        (-33.139, 0.4, (1.7859, 43.9)),
        (11.811, 0.467, None),  # 10
        (9.759, 1.389, (1.94595, 18)),
        (40.8, d12, None),
        (INF, 0.3, None),  # 13: stop
        (4.917, 1.834, (1.60602, 57.4)),
        (-12.3, 0.01, (1.56732, 42.8)),  # 15
        (-12.3, 0.744, (1.84666, 23.8)),
        (-20.458, 1.34, None),
        (10.299, 0.803, (1.9954, 20.7)),
        (5.316, d19, None),
        (11.888, 1.577, (1.51835, 70.3)),  # 20
        (-586.414, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8284276B2/table-39")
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
