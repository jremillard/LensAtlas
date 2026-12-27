"""US8004585B2/embodiment-9: zoom lens, 14 elements, 14.4 to 43.971 mm, f/3.61 to 5.32. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d19, d25
    1: (14.3999, 3.60603, 40.5114, 0.5, 3.2373, 10.9135, 5.1918, 25.095315),
    2: (25.1622, 4.55238, None, 11.2352, 3.3918, 6.1013, 2.6745, 31.532484),
    3: (43.9705, 5.32062, None, 22.4826, 4.1968, 2.5999, 2.0, 38.417723),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.0, -6.87649e-05, 1.14968e-07, -4.14869e-09),
}  # fmt: skip


def rows(d4, d10, d12, d19, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (35.5735, 1.2, (1.84666, 23.8)),  # 1
        (24.3909, 0.01, (1.56732, 42.8)),
        (24.3909, 8.2125, (1.72916, 54.7)),
        (112.4975, d4, None),
        (29.4623, 0.7, (1.883, 40.8)),  # 5
        (8.553, 3.9078, None),
        (49.0816, 0.7, (1.8042, 46.5)),
        (14.9017, 0.1502, None),
        (11.2282, 2.6686, (1.88627, 20.9)),
        (38.1757, d10, None),  # 10
        (-21.5774, 0.8, (1.8042, 46.5)),
        (-208.5869, d12, None),
        (INF, 0.8, None),  # 13: stop
        (38.6238, 2.5533, (1.65741, 58.1)),
        (-8.4683, 0.01, (1.56732, 42.8)),  # 15
        (-8.4683, 0.7, (1.81573, 36.6)),
        (-20.6478, 2.0, None),
        (-49.3702, 0.8, (1.72916, 54.7)),
        (-275.2812, d19, None),
        (72.1545, 2.176, (1.73185, 54.3)),  # 20
        (-31.3214, 0.1501, None),
        (16.938, 4.3226, (1.48749, 70.4)),
        (-23.2245, 0.1, None),
        (56.1128, 0.8, (1.8173, 35.6)),
        (12.1813, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004585B2/embodiment-9")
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
