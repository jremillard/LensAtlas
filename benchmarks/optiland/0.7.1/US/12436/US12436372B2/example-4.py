"""US12436372B2/example-4: zoom lens, 23 elements, 103 to 295 mm, f/2.9 to 2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d8, d16, d34, d37, d39
    1: (103.0, 2.9, 11.86, 5.83, 82.31, 6.72, 5.01, 27.9),
    2: (167.33, 2.91, 7.37, 46.3, 41.84, 9.37, 4.2, 26.05),
    3: (295.0, 2.91, 4.19, 87.14, 1.0, 4.67, 9.54, 25.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    41: (0.0, -1.73775e-06, 1.43818e-10, -1.24546e-12, 1.73713e-15, -5.94146e-19),
}  # fmt: skip


def rows(d8, d16, d34, d37, d39):
    """Surfaces 1 to 43: radius, thickness, (index, Abbe number)."""
    return [
        (318.412, 9.6, (1.48749, 70.2)),  # 1
        (-861.108, 0.5, None),
        (150.245, 12.24, (1.43387, 95.1)),
        (9401.3, 7.0, None),
        (111.079, 14.21, (1.497, 81.5)),  # 5
        (-1731.157, 0.2, None),
        (-1429.819, 2.4, (1.6134, 44.3)),
        (100.324, d8, None),
        (-6502.891, 1.8, (1.58144, 40.8)),
        (58.931, 7.68, None),  # 10
        (-110.449, 1.6, (1.497, 81.5)),
        (198.706, 0.3, None),
        (101.587, 5.82, (1.85478, 24.8)),
        (-370.711, 1.6, None),
        (-131.451, 1.6, (1.76385, 48.5)),  # 15
        (885.349, d16, None),
        (139.669, 5.94, (1.497, 81.5)),
        (-250.111, 0.5, None),
        (79.286, 9.55, (1.497, 81.5)),
        (-110.681, 1.8, (1.7859, 44.2)),  # 20
        (168.957, 0.5, None),
        (67.931, 6.88, (1.497, 81.5)),
        (8851.483, 3.89, None),
        (INF, 17.94, None),  # 24: stop
        (18059.683, 4.63, (1.84666, 23.8)),  # 25
        (-78.373, 1.5, (1.72342, 38)),
        (50.231, 3.73, None),
        (86.093, 1.5, (1.89286, 20.4)),
        (49.267, 6.22, (1.72916, 54.7)),
        (-265.136, 0.3, None),  # 30
        (77.83, 2.83, (1.804, 46.5)),
        (190.511, 1.5, None),
        (38.86, 2.83, (1.6516, 58.5)),
        (55.133, d34, None),
        (334.84, 2.79, (1.89286, 20.4)),  # 35
        (-158.15, 1.5, (1.7725, 49.6)),
        (46.681, d37, None),
        (57.104, 1.5, (1.755, 52.3)),
        (39.022, d39, None),
        (74.395, 11.11, (1.58313, 59.4)),  # 40
        (-70.264, 8.49, None),
        (-46.66, 1.4, (1.64769, 33.8)),
        (-141.783, 35.45, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12436372B2/example-4")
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
