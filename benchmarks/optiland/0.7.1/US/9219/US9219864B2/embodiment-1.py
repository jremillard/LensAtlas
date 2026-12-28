"""US9219864B2/embodiment-1: zoom lens, 14 elements, 10.3 to 17.46 mm, f/4.64 to 5.71. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d10, d21, d23, d26
    1: (10.3, 4.64, 52.98, 18.12, 1.25, 3.8, 35.35),
    2: (13.96, 5.19, 44.37, 7.58, 1.57, 3.48, 42.66),
    3: (17.46, 5.71, 38.04, 1.64, 1.9, 3.15, 49.42),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.475949, -3.84236e-05, -7.6339e-08, -6.26237e-10, 3.48984e-12, -1.12759e-14),
    26: (0.0, 1.25041e-05, -1.14292e-07, 4.98491e-09, -1.03089e-10, 7.40509e-13),
}  # fmt: skip


def rows(d10, d21, d23, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (55.999, 1.2, (1.7725, 49.6)),  # 1
        (18.939, 0.21, None),
        (18.794, 3.0, (1.52996, 55.8)),
        (12.302, 13.97, None),
        (27.078, 0.85, (1.7725, 49.6)),  # 5
        (11.734, 5.86, None),
        (-18.556, 0.86, (1.59522, 67.7)),
        (-193.388, 0.15, None),
        (43.637, 3.35, (1.72047, 34.7)),
        (-36.162, d10, None),  # 10
        (-51.134, 1.22, (1.48749, 70.2)),
        (-31.161, 1.29, None),
        (24.67, 0.8, (1.91082, 35.3)),
        (10.275, 2.98, (1.60342, 38)),
        (-52.144, 2.17, None),  # 15
        (INF, 4.04, None),  # 16: stop
        (-69.148, 0.8, (1.83481, 42.7)),
        (10.223, 3.33, (1.64769, 33.8)),
        (-84.53, 0.15, None),
        (16.445, 4.22, (1.497, 81.5)),  # 20
        (-16.445, d21, None),
        (-43.861, 0.7, (1.91082, 35.3)),
        (54.842, d23, None),
        (83.184, 0.8, (1.91082, 35.3)),
        (12.879, 7.14, (1.58313, 59.4)),  # 25
        (-19.588, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9219864B2/embodiment-1")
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
