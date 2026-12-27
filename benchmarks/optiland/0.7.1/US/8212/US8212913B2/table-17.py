"""US8212913B2/table-17: zoom lens, 12 elements, 4.75 to 82.741 mm, f/2.92 to 4.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21, d23
    1: (4.7498, 2.91629, 38.5639, 0.6, 28.1433, 5.2303, 5.7329, 0.878872),
    2: (32.8767, 3.58178, None, 25.7365, 2.8125, 5.9886, 11.8929, 0.910243),
    3: (82.7408, 4.52707, None, 33.3146, 1.2833, 19.603, 3.0057, 1.229137),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 2.08057e-04, -4.56459e-06, -3.08046e-08, 3.483e-10),
    9: (0.0, 1.54485e-04, -4.79284e-06, -6.0025e-08, 1.12453e-09),
    16: (0.0, -3.95764e-04, -6.28427e-06, -2.8121e-07, 3.38877e-09),
    19: (0.0, -2.59893e-05, 1.89811e-06, -2.31733e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (46.13135, 1.15, (1.84666, 23.8)),  # 1
        (31.95861, 4.8124, (1.497, 81.6)),
        (INF, 0.15, None),
        (30.38811, 2.8874, (1.62299, 58.1)),
        (73.0439, d5, None),  # 5
        (42.1733, 0.7, (1.90366, 31.3)),
        (7.26077, 4.3028, None),
        (-27.15662, 0.55, (1.66547, 55.2)),
        (23.12958, 0.8334, None),
        (16.95297, 2.0, (1.92286, 20.9)),  # 10
        (-63.29959, 0.55, (1.83481, 42.7)),
        (68.72884, d12, None),
        (INF, 0.9625, None),  # 13: stop
        (8.08916, 1.8983, (1.6968, 55.5)),
        (45.6531, 2.2914, None),  # 15
        (10.08033, 1.4829, (1.66547, 55.2)),
        (-24.83782, 0.4492, (1.71736, 29.5)),
        (6.71627, d18, None),
        (13.92874, 2.8874, (1.60602, 57.4)),
        (-9.81032, 0.5498, (1.68893, 31.2)),  # 20
        (-37.6645, d21, None),
        (INF, 1.466, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8212913B2/table-17")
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
