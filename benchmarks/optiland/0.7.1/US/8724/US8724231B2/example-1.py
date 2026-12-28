"""US8724231B2/example-1: zoom lens, 12 elements, 5.18 to 66.05 mm, f/3.07 to 6.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d12, d20, d22, d24, d26
    1: (5.18, 3.07, 33.59, 0.5, 18.28, 1.36, 4.68, 8.1, 2.3756),
    2: (22.0, 4.67, 8.89, 11.14, 6.91, 12.73, 5.05, 7.72, 2.393108),
    3: (66.05, 6.42, 2.98, 16.87, 4.3, 15.29, 10.75, 1.97, 2.418019),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.26626, 1.25506e-04, -1.40891e-05, 1.00423e-06, -2.39914e-08),
    13: (-0.23375, -3.57071e-05, -1.50723e-06, 1.80588e-08, 0.0),
    14: (0.0, 4.19704e-05, 0.0, 0.0, 0.0),
    23: (0.0, -2.08667e-04, 1.3819e-06, -2.20568e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d20, d22, d24, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (36.28, 1.1, (1.84666, 23.8)),  # 1
        (22.075, 5.0, (1.497, 81.5)),
        (3819.484, 0.1, None),
        (21.953, 3.4, (1.713, 53.9)),
        (83.784, d5, None),  # 5
        (67.363, 1.05, (1.84954, 40.1)),
        (7.239, 2.86, None),
        (-11.608, 0.6, (1.883, 40.8)),
        (8.601, 0.19, None),
        (9.629, 2.04, (1.94595, 18)),  # 10
        (-92.242, 4.8, None),
        (INF, d12, None),
        (8.197, 2.52, (1.55332, 71.7)),
        (-83.098, 1.0, None),
        (INF, 1.0, None),  # 15: stop
        (9.731, 0.6, (1.84666, 23.8)),
        (6.137, 1.4, None),
        (10.932, 3.42, (1.54814, 45.8)),
        (-10.241, 0.6, (1.8061, 33.3)),
        (-44.165, d20, None),  # 20
        (-16.021, 0.7, (1.7725, 49.6)),
        (232.382, d22, None),
        (14.352, 3.61, (1.48749, 70.2)),
        (-13.063, d24, None),
        (INF, 0.8, (1.51633, 64.1)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8724231B2/example-1")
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
