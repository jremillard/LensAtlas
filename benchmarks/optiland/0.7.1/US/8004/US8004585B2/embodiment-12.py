"""US8004585B2/embodiment-12: zoom lens, 16 elements, 12.251 to 58.5 mm, f/3.6 to 5.7. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d13, d16, d22, d29
    1: (12.251, 3.60055, 43.5988, 0.8, 11.2845, 2.0562, 6.5213, 14.233312),
    2: (26.7706, 5.1005, None, 10.1196, 4.7436, 2.3579, 2.2586, 27.638391),
    3: (58.4997, 5.70104, None, 20.3594, 1.2, 3.1478, 1.2271, 41.547939),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 3.77145e-05, -3.2766e-07, 4.20835e-09, -3.84294e-11, 1.53222e-13),
    16: (0.0, 3.61692e-05, -6.05514e-08, -1.68025e-09, 0.0, 0.0),
    25: (0.0, -9.27327e-05, -7.61534e-07, -1.95775e-09, 2.5842e-10, -3.50474e-12),
}  # fmt: skip


def rows(d5, d13, d16, d22, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (80.0, 1.2, (1.84666, 23.8)),  # 1
        (35.2394, 4.6049, (1.62299, 58.1)),
        (146.605, 0.1, None),
        (32.9943, 4.1736, (1.8042, 46.5)),
        (121.463, d5, None),  # 5
        (56.1639, 1.2, (1.85976, 40.5)),
        (8.1233, 4.3525, None),
        (-21.4565, 0.7, (1.883, 40.8)),
        (34.6483, 0.713, None),
        (22.5917, 2.5995, (1.92286, 20.9)),  # 10
        (-28.9377, 0.8386, None),
        (-13.1435, 0.8, (1.8042, 46.5)),
        (-30.7566, d13, None),
        (19.2357, 0.7, (1.81183, 28.8)),
        (10.7373, 2.4228, (1.64139, 56)),  # 15
        (-36.3936, d16, None),
        (INF, 0.8, None),  # 17: stop
        (14.0644, 2.4307, (1.63547, 59.4)),
        (-37.4782, 0.1, None),
        (48.448, 2.0468, (1.51782, 55.4)),  # 20
        (-14.0811, 0.8, (1.80429, 46.4)),
        (13.5004, d22, None),
        (18.7784, 3.5052, (1.48749, 70.4)),
        (-15.0317, 0.0998, None),
        (-38.2271, 1.2, (1.684, 31.3)),  # 25
        (24.6473, 0.4743, None),
        (48.8799, 3.7352, (1.56071, 43.9)),
        (-10.2297, 0.7, (1.8042, 46.5)),
        (-35.259, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004585B2/embodiment-12")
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
