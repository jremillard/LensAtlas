"""US12625353B2/example-9: zoom lens, 12 elements, 20.6 to 48.5 mm, f/4.1 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d17, d19, d21
    1: (20.6, 4.1, 46.39, 27.59, 1.87, 8.0, 1.0),
    2: (31.63, 5.2, None, 15.18, 1.0, 8.87, 13.41),
    3: (48.5, 5.88, None, 2.76, 2.8, 7.06, 25.83),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -6.21287e-06, -3.14036e-09, 4.98296e-11),
    4: (0.0, -1.07881e-05, -4.82882e-09, 3.27804e-11),
    20: (0.0, -8.73827e-05, 8.9956e-08, 8.68479e-10),
    21: (0.0, -9.07138e-05, 3.54526e-08, -2.60413e-10),
}  # fmt: skip


def rows(d6, d17, d19, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (44.975, 1.0, (1.90043, 37.4)),  # 1
        (19.088, 8.42, None),
        (-122.965, 1.0, (1.497, 81.5)),
        (22.025, 3.28, None),
        (27.492, 5.0, (1.85025, 30.1)),  # 5
        (75.03, d6, None),
        (389.049, 4.0, (1.618, 63.4)),
        (-55.585, 1.0, None),
        (22.126, 4.47, (1.6425, 58.4)),
        (-24.638, 1.21, (1.804, 46.5)),  # 10
        (185.238, 4.57, None),
        (INF, 3.8, None),  # 12: stop
        (32.366, 1.5, (1.90043, 37.4)),
        (11.698, 3.32, (1.59282, 68.6)),
        (-97.476, 0.15, None),  # 15
        (35.347, 1.24, (1.90043, 37.4)),
        (109.671, d17, None),
        (41.899, 0.8, (1.62588, 35.7)),
        (13.676, d19, None),
        (-195.423, 3.0, (1.5311, 55.9)),  # 20
        (-1002.757, d21, None),
        (-71.131, 6.0, (1.84666, 23.8)),
        (-46.818, 14.78, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12625353B2/example-9")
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
