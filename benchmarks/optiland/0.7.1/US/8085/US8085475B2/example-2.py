"""US8085475B2/example-2: zoom lens, 16 elements, 7.205 to 13.617 mm, f/4 to 4.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d9, d13, d23, d25, d28
    1: (7.2052, 4.00224, 59.1763, 19.1344, 1.9956, 2.5108, 5.1707, 15.386387),
    2: (9.904, 3.85285, None, 9.1208, 2.0689, 2.01, 10.9634, 15.389931),
    3: (13.6166, 4.0943, None, 1.8888, 1.2998, 1.85, 18.0525, 15.40279),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-0.393507, -2.91092e-05, -9.83771e-08, -1.09494e-09, 7.8971e-12, -4.73408e-14),
    28: (0.0, 5.27176e-05, 2.51049e-07, -5.9752e-09, 8.53715e-11, -4.07934e-13),
}  # fmt: skip


def rows(d9, d13, d23, d25, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (32.4702, 2.0, (1.8042, 46.5)),  # 1
        (20.0318, 6.2737, None),
        (28.5986, 1.8, (1.8042, 46.5)),
        (16.57, 2.7009, None),
        (20.5213, 1.7, (1.808, 40.9)),  # 5
        (11.4455, 8.0725, None),
        (-100.7502, 1.0, (1.497, 81.6)),
        (19.5801, 4.0041, (1.8061, 33.3)),
        (92.8867, d9, None),
        (18.8595, 0.7, (1.7433, 49.2)),  # 10
        (6.7434, 2.2504, (1.6727, 32.2)),
        (116.2534, 1.8956, None),
        (INF, d13, None),  # 13: stop
        (595.9506, 0.7, (1.84666, 23.8)),
        (13.8268, 2.3462, (1.5168, 64.2)),  # 15
        (-21.1265, 1.3208, None),
        (-9.7039, 0.8, (1.5168, 64.2)),
        (20.9908, 2.8726, (1.497, 81.6)),
        (-15.7188, 0.2, None),
        (-58.6471, 1.9785, (1.497, 81.6)),  # 20
        (-20.6227, 0.2, None),
        (41.4694, 3.238, (1.497, 81.6)),
        (-20.8236, d23, None),
        (26.6475, 0.8, (1.51823, 59)),
        (17.5329, d25, None),  # 25
        (81.8202, 0.9, (1.80518, 25.5)),
        (27.2707, 3.5813, (1.523, 70.1)),
        (-40.3793, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8085475B2/example-2")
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
