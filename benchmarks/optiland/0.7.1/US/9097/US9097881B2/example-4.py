"""US9097881B2/example-4: zoom lens, 12 elements, 10.3 to 29.1 mm, f/3.63 to 5.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d8, d18, d23
    1: (10.3, 3.63, 40.12, 23.6823, 0.96721, 18.49472),
    2: (17.3, 4.35, 25.59, 9.7015, 1.02197, 26.58717),
    3: (29.1, 5.83, 15.78, 1.44017, 0.99017, 40.52334),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.3204, -4.72344e-06, 1.65253e-07, -1.4879e-09, -9.66922e-13),
    9: (0.0, -1.27907e-05, -7.54124e-08, 0.0, 0.0),
    23: (-7.2766, 6.20471e-05, 5.84177e-07, -2.35856e-09, 0.0),
}  # fmt: skip


def rows(d8, d18, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (21.1624, 1.3, (1.851348, 40.1)),  # 1
        (9.1533, 5.6715, None),
        (183.3314, 1.0, (1.882997, 40.76)),
        (16.4545, 1.9218, None),
        (22.9775, 2.0, (1.84666, 23.78)),  # 5
        (38.6113, 0.2, None),
        (19.9798, 2.0, (1.80809, 22.79)),
        (43.9471, d8, None),
        (18.8319, 0.8, (1.83441, 37.28)),
        (10.9539, 2.0, (1.729157, 54.66)),  # 10
        (58.3204, 4.45228, None),
        (INF, 1.85, None),  # 12: stop
        (20.4401, 1.7293, (1.48749, 70.4)),
        (-55.3404, 1.5, None),
        (33.397, 1.85, (1.6172, 54.01)),  # 15
        (-18.7603, 1.0, (1.755199, 27.51)),
        (-59.2931, 0.6, None),
        (INF, d18, None),
        (-83.0798, 0.8, (1.8061, 40.94)),
        (13.0017, 1.3, (1.6779, 55.4)),  # 20
        (24.8837, 1.358, None),
        (-266.4009, 1.15, (1.73077, 40.51)),
        (-38.714, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9097881B2/example-4")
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
