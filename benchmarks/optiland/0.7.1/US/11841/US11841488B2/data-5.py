"""US11841488B2/data-5: zoom lens, 21 elements, 24.72 to 200 mm, f/4.12 to 6.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d24, d37
    1: (24.72, 4.12, 37.55, 1.32, 21.97, 8.45, 14.51),
    2: (70.54, 5.66, 17.05, 27.03, 10.37, 3.2, 41.28),
    3: (200.0, 6.41, 6.17, 53.37, 2.35, 1.0, 57.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    25: (0.0, 3.84212e-06, 1.7259e-07, -8.11091e-09, 9.58508e-11, -4.31421e-13),
    26: (0.0, 3.30206e-05, 1.41088e-07, -7.15728e-09, 7.8818e-11, -3.28895e-13),
}  # fmt: skip


def rows(d5, d13, d24, d37):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (120.412, 1.85, (1.90366, 31.3)),  # 1
        (66.203, 8.65, (1.497, 81.5)),
        (-901.353, 0.15, None),
        (67.844, 6.55, (1.618, 63.3)),
        (636.631, d5, None),  # 5
        (248.838, 1.28, (1.8515, 40.8)),
        (19.861, 4.86, None),
        (-55.253, 1.09, (1.8515, 40.8)),
        (47.17, 0.61, None),
        (34.885, 4.19, (1.92286, 20.9)),  # 10
        (-66.547, 0.93, None),
        (-30.461, 1.03, (1.7725, 49.6)),
        (672.724, d13, None),
        (INF, 0.35, None),  # 14: stop
        (31.737, 2.87, (1.76182, 26.5)),  # 15
        (-168.821, 0.15, None),
        (19.509, 3.28, (1.56732, 42.8)),
        (309.261, 0.82, (2.001, 29.1)),
        (22.249, 2.53, None),
        (34.965, 0.8, (2.00069, 25.5)),  # 20
        (18.128, 5.07, (1.72, 43.7)),
        (-63.323, 2.25, None),
        (-26.498, 0.8, (2.001, 29.1)),
        (-111.847, d24, None),
        (57.849, 1.82, (1.5311, 55.9)),  # 25
        (91.586, 2.04, None),
        (-134.898, 1.25, (1.85478, 24.8)),
        (177.492, 4.98, (1.59282, 68.6)),
        (-29.167, 0.15, None),
        (45.03, 5.73, (1.497, 81.5)),  # 30
        (-37.22, 3.73, None),
        (78.768, 1.73, (1.80518, 25.4)),
        (190.055, 1.1, (1.61772, 49.8)),
        (24.341, 15.54, None),
        (-50.217, 1.28, (1.83481, 42.7)),  # 35
        (46.993, 6.31, (1.84666, 23.8)),
        (-110.119, d37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11841488B2/data-5")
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
