"""US9684154B2/example-1: zoom lens, 16 elements, 10.3 to 97 mm, f/4.11 to 5.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d25, d28
    1: (10.3, 4.10582, 39.58845, 1.8, 26.66538, 2.21304, 3.82473, 13.049363),
    2: (35.0, 5.8908, None, 19.37763, 7.08688, 4.15113, 1.88667, 24.701685),
    3: (60.0, 5.89975, None, 32.0, 5.31318, 3.20959, 2.82824, 26.646761),
    4: (97.0, 5.86696, None, 35.69237, 2.2, 2.2, 3.83771, 36.953257),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.1909, -2.8147e-05, -5.3506e-07, 1.1552e-08, -2.2019e-10),
    23: (-5.9782, -5.8734e-05, 1.1956e-06, -1.7779e-08, 9.8475e-11),
    26: (19.0, -8.2284e-05, 4.9002e-06, -8.0399e-08, 6.7936e-09),
}  # fmt: skip


def rows(d5, d13, d22, d25, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (101.7859, 1.4, (1.95, 29.37)),  # 1
        (32.5483, 6.85, (1.49782, 82.52)),
        (507.089, 0.1, None),
        (37.3347, 4.85, (1.882997, 40.76)),
        (300.9596, d5, None),  # 5
        (78.3556, 1.0, (1.8061, 40.74)),
        (8.1498, 6.15, None),
        (-15.0638, 1.0, (1.882997, 40.76)),
        (-111.9446, 0.15, None),
        (40.1532, 3.6, (1.80809, 22.79)),  # 10
        (-17.3545, 0.6, None),
        (-13.7038, 1.0, (1.90265, 35.7)),
        (-22.0248, d13, None),
        (INF, 1.5, None),  # 14: stop
        (29.5784, 1.0, (2.00069, 25.45)),  # 15
        (18.6363, 2.8, (1.5168, 64.1)),
        (-55.7763, 2.0, None),
        (24.2391, 2.15, (1.5168, 64.1)),
        (858.3278, 0.1, None),
        (17.6507, 4.1, (1.49782, 82.52)),  # 20
        (-15.2742, 1.9, (1.95, 29.37)),
        (-23.3096, d22, None),
        (-14.7112, 1.35, (1.8061, 40.74)),
        (31.5094, 2.3, (1.80809, 22.79)),
        (-28.7594, d25, None),  # 25
        (32.3594, 5.3, (1.51612, 63.84)),
        (-5.738, 1.9, (1.90265, 35.7)),
        (-44.3875, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9684154B2/example-1")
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
