"""US8867145B2/embodiment-6: zoom lens, 12 elements, 14.4 to 43.416 mm, f/3.63 to 5.71. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d24
    1: (14.3998, 3.62556, 39.7851, 0.4, 3.47, 11.5568, 23.465322),
    2: (25.0031, 4.79091, None, 7.9148, 3.3706, 5.9663, 33.251053),
    3: (43.4155, 5.70944, None, 16.0673, 3.6362, 2.1337, 46.042766),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.0, 3.66811e-04, 1.81869e-06, -6.63412e-09, 7.91954e-11),
    20: (0.0, 3.72321e-04, 2.25209e-06, 4.28346e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (34.9885, 1.2, (1.84666, 23.8)),  # 1
        (24.9514, 0.7, None),
        (25.3257, 5.2739, (1.58913, 61.3)),
        (-1117.0955, d4, None),
        (36.5927, 0.7, (1.7725, 49.6)),  # 5
        (9.8893, 5.02, None),
        (-49.582, 0.7, (1.7725, 49.6)),
        (15.1914, 0.2, None),
        (13.7487, 2.7019, (1.84666, 23.8)),
        (289.9846, d10, None),  # 10
        (-11.944, 0.7, (1.713, 53.9)),
        (-20.1638, d12, None),
        (597.6645, 1.5, (1.713, 53.9)),
        (-44.155, 1.5, None),
        (INF, 0.5, None),  # 15: stop
        (16.1022, 3.1865, (1.62299, 58.1)),
        (-14.8084, 0.7, (1.8061, 33.3)),
        (392.1724, 8.758, None),
        (103.7293, 1.5604, (1.52996, 55.8)),
        (-107.791, 0.1879, None),  # 20
        (16.6442, 4.0, (1.48749, 70.4)),
        (-12.7481, 0.6828, None),
        (-11.1369, 0.8, (1.7725, 49.6)),
        (-133.8418, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8867145B2/embodiment-6")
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
