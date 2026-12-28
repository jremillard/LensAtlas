"""US12645058B2/example-1: zoom lens, 10 elements, 55.72 to 202.99 mm, f/5.19 to 7.28. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d3, d6, d11, d15, d18
    1: (55.72, 5.19, 13.77, 14.77, 21.16, 4.61, 9.68, 33.31),
    2: (131.14, 6.53, 5.95, 44.38, 10.97, 1.01, 6.01, 50.77),
    3: (202.99, 7.28, 3.85, 57.83, 4.47, 1.0, 2.44, 60.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, 5.54876e-05, 1.06102e-07, -1.2823e-09, 2.87863e-11, -3.2325e-14),
}  # fmt: skip


def rows(d3, d6, d11, d15, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (45.825, 1.5, (1.91082, 35.2)),  # 1
        (33.201, 5.15, (1.497, 81.5)),
        (-334.892, d3, None),
        (-49.993, 0.8, (1.7725, 49.6)),
        (14.423, 2.23, (2.0509, 26.9)),  # 5
        (27.415, d6, None),
        (INF, 0.38, None),  # 7: stop
        (20.369, 3.3, (1.48749, 70.2)),
        (-47.315, 4.76, None),
        (-17.892, 1.0, (1.84666, 23.9)),  # 10
        (-33.732, d11, None),
        (32.322, 3.39, (1.497, 81.5)),
        (-19.312, 0.82, None),
        (-26.496, 1.9, (1.5311, 55.9)),
        (-34.445, d15, None),  # 15
        (-218.57, 1.5, (1.89286, 20.4)),
        (-34.943, 0.7, (1.7725, 49.6)),
        (23.223, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12645058B2/example-1")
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
