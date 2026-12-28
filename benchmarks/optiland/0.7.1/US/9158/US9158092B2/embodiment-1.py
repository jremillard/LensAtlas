"""US9158092B2/embodiment-1: zoom lens, 14 elements, 45.168 to 167.238 mm, f/4.16 to 5.84. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d19, d21, d23, d25
    1: (45.1684, 4.15704, 13.5369, 1.9704, 25.7814, 2.9764, 23.0885, 1.6369, 14.602537),
    2: (87.7062, 5.44688, 6.8993, 15.2517, 12.5001, 6.2268, 17.7935, 3.6816, 14.601138),
    3: (167.2377, 5.83639, 3.6302, 26.9947, 0.7571, 2.1414, 19.9087, 5.6518, 14.598947),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -8.988e-06, -4.12e-08, 1.296e-10, -1.179e-11),
    12: (0.0, 1.415e-05, -1.888e-08, -1.017e-09, -3.781e-12),
    17: (0.0, -1.875e-05, -7.53e-08, 2.312e-10, 1.938e-13),
}  # fmt: skip


def rows(d5, d10, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (44.277, 4.2, (1.48749, 70.4)),  # 1
        (INF, 0.2, None),
        (38.426, 1.2, (1.801, 35)),
        (23.093, 6.0, (1.497, 81.6)),
        (139.112, d5, None),  # 5
        (400.0, 0.6, (1.8045, 39.6)),
        (12.142, 2.0, (1.92286, 20.9)),
        (25.5, 1.81, None),
        (-43.775, 0.6, (1.8042, 46.5)),
        (67.773, d10, None),  # 10
        (17.735, 4.2, (1.80755, 40.9)),
        (-396.274, 2.0, None),
        (INF, 1.7, None),  # 13: stop
        (75.477, 0.6, (1.90366, 31.3)),
        (11.835, 3.2, (1.497, 81.6)),  # 15
        (55.716, 0.76, None),
        (21.353, 3.6, (1.5825, 59.4)),
        (-21.353, 0.6, (1.7552, 27.5)),
        (-34.727, d19, None),
        (44.246, 0.5, (1.72916, 54.7)),  # 20
        (15.083, d21, None),
        (-16.274, 0.7, (1.72916, 54.7)),
        (-74.534, d23, None),
        (-147.971, 3.0, (1.84666, 23.8)),
        (-23.425, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9158092B2/embodiment-1")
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
