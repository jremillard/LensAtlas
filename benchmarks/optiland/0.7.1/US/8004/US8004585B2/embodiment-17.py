"""US8004585B2/embodiment-17: zoom lens, 12 elements, 12.37 to 58.2 mm, f/3.57 to 5.79. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d17, d23
    1: (12.37, 3.56995, 43.108, 0.8, 17.1604, 2.2642, 7.7415, 14.249049),
    2: (26.8312, 4.89113, None, 12.4979, 5.9161, 6.027, 1.9449, 30.0186),
    3: (58.2002, 5.78961, None, 29.9184, 1.2471, 3.8046, 0.9247, 42.804471),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 1.14451e-05, -9.67896e-08, -3.12143e-09, 0.0, 0.0),
    12: (0.0, -8.09473e-05, 2.35817e-06, -5.50379e-08, 0.0, 0.0),
    13: (0.0, -5.63697e-05, 2.26951e-06, -5.35582e-08, 0.0, 0.0),
    20: (0.0, -6.16776e-05, -5.26771e-07, -8.63502e-09, 3.94452e-10, -3.94169e-12),
}  # fmt: skip


def rows(d5, d11, d13, d17, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (81.1837, 1.2, (1.84666, 23.8)),  # 1
        (47.929, 4.3114, (1.62299, 58.1)),
        (270.7651, 0.1, None),
        (55.4698, 2.96, (1.8042, 46.5)),
        (152.0196, d5, None),  # 5
        (35.0, 0.7, (1.90366, 31.3)),
        (9.5905, 6.1068, None),
        (-18.7605, 1.1, (1.68966, 53)),
        (27.2068, 0.2045, None),
        (21.958, 2.1035, (1.94595, 18)),  # 10
        (518.2829, d11, None),
        (57.663, 1.5588, (1.66547, 55.2)),
        (-25.8397, d13, None),
        (INF, 0.8, None),  # 14: stop
        (12.3208, 4.5, (1.48749, 70.4)),  # 15
        (53.3447, 2.9411, (1.84666, 23.8)),
        (14.9093, d17, None),
        (19.5117, 5.0, (1.48749, 70.4)),
        (-23.8423, 0.9684, None),
        (-34.7041, 1.1, (1.84666, 23.8)),  # 20
        (23.2197, 2.1941, None),
        (27.0865, 4.4398, (1.7552, 27.5)),
        (-40.2711, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004585B2/embodiment-17")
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
