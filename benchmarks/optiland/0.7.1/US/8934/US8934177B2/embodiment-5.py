"""US8934177B2/embodiment-5: zoom lens, 13 elements, 14.42 to 67.899 mm, f/3.6 to 5.77. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d19, d21, d23
    1: (14.4199, 3.605, 39.8162, 1.0, 29.6722, 3.1, 6.4926, 14.94874),
    2: (31.2913, 5.15031, None, 8.8452, 14.1124, 5.2578, 12.0491, 14.948371),
    3: (67.8989, 5.7691, None, 17.2839, 2.1055, 9.0132, 11.8621, 14.94668),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 1.57162e-06, 0.0),
    16: (0.0, 1.51023e-04, 0.0),
    17: (0.0, -2.1882e-05, -9.64599e-08),
    23: (0.0, -2.16478e-05, -1.1638e-07),
}  # fmt: skip


def rows(d4, d10, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (33.9739, 1.3, (1.84666, 23.8)),  # 1
        (22.4366, 8.3343, (1.72916, 54.7)),
        (418.6981, 0.1, (1.5134, 52.9)),
        (567.3053, d4, None),
        (249.4269, 1.15, (1.91082, 35.2)),  # 5
        (11.7997, 5.4453, None),
        (-32.3106, 0.85, (1.6968, 55.5)),
        (46.0367, 0.15, None),
        (24.3143, 2.2822, (1.94595, 18)),
        (105.2709, d10, None),  # 10
        (INF, 1.5, None),  # 11: stop
        (10.4826, 2.3641, (1.71736, 29.5)),
        (15.5764, 0.15, None),
        (11.7408, 0.5, (1.90366, 31.3)),
        (6.8861, 4.4306, (1.5067, 70.5)),  # 15
        (106.2031, 2.2009, None),
        (33.3577, 2.9144, (1.587, 59.6)),
        (-10.9261, 0.5, (1.8061, 33.3)),
        (-18.905, d19, None),
        (889.5767, 0.6, (1.8045, 39.6)),  # 20
        (11.7812, d21, None),
        (54.3366, 4.0132, (1.5067, 70.5)),
        (-40.4859, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8934177B2/embodiment-5")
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
