"""US8014079B2/table-5: zoom lens, 9 elements, 4.617 to 43.112 mm, f/3.61 to 6.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d17, d19
    1: (4.6175, 3.60832, 40.2454, 0.3, 14.2762, 6.0866, 2.4999, 0.914574),
    2: (14.1211, 5.11154, None, 7.2677, 4.5263, 8.0162, 7.6366, 0.945564),
    3: (43.1119, 6.10735, None, 17.0255, 1.3, 17.9879, 4.5314, 1.006726),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 7.60331e-06, -1.40064e-08, 5.18064e-12),
    9: (0.0, -7.53498e-05, 5.33523e-06, -1.30091e-07),
    13: (0.0, -2.27244e-03, -1.03594e-04, -1.57293e-05),
    16: (0.0, -6.83863e-05, 1.6008e-06, -1.5013e-08),
}  # fmt: skip


def rows(d3, d9, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (17.1772, 0.5, (1.84666, 23.8)),  # 1
        (12.8204, 3.398, (1.58332, 59.1)),
        (-1040.0353, d3, None),
        (49.0579, 0.3, (1.8047, 41)),
        (4.7033, 2.7638, None),  # 5
        (-12.7714, 0.3, (1.74993, 45.4)),
        (20.3646, 0.1424, None),
        (12.6771, 1.1316, (1.99537, 20.7)),
        (-161.4051, d9, None),
        (INF, 0.4, None),  # 10: stop
        (4.3881, 1.958, (1.51742, 52.1)),
        (-21.7175, 0.5292, None),
        (6.6734, 0.9875, (1.684, 31.3)),
        (27.4309, 0.4098, (1.99537, 20.7)),
        (4.9369, d15, None),  # 15
        (10.4469, 1.6647, (1.5161, 63.4)),
        (41.1291, d17, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8014079B2/table-5")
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
