"""US8576493B2/embodiment-3: zoom lens, 9 elements, 14.4 to 41.04 mm, f/3.61 to 5.97. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d6, d8, d18
    1: (14.3996, 3.6051, 40.0638, 6.4766, 27.6769, 27.546043),
    2: (24.3061, 4.70026, None, 7.7789, 11.485, 39.824898),
    3: (41.0397, 5.97444, None, 6.3814, 2.7904, 59.749554),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -3.8569e-05, -3.5804e-07, 2.74548e-10, -7.96554e-12),
    6: (0.0, -1.0009e-05, 1.41498e-07, -4.01456e-10, 1.4055e-12),
    9: (0.0, -5.29022e-05, -1.13392e-07, -9.06681e-09, -1.51815e-10),
    10: (0.0, 1.79136e-05, -1.59267e-07, -1.1767e-08, -9.67804e-11),
}  # fmt: skip


def rows(d6, d8, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (41.914, 1.3, (1.58913, 61.3)),  # 1
        (12.9504, 6.2048, None),
        (33.2738, 1.4811, (1.5436, 56)),
        (15.5887, 3.2505, None),
        (22.983, 3.6854, (1.6074, 27)),  # 5
        (135.4664, d6, None),
        (-21.7094, 1.0, (1.58913, 61.3)),
        (-49.9483, d8, None),
        (17.8706, 3.4505, (1.6082, 57.8)),
        (-63.2247, 0.4049, None),  # 10
        (INF, 1.711, None),  # 11: stop
        (127.0567, 0.8, (1.72342, 38)),
        (11.3526, 4.7235, (1.60729, 59.5)),
        (-20.825, 0.5082, None),
        (154.8663, 0.8, (1.744, 44.8)),  # 15
        (15.0291, 6.1233, None),
        (31.239, 2.1997, (1.53315, 58.1)),
        (715.2375, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8576493B2/embodiment-3")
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
