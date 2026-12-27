"""US8339501B2/embodiment-11: zoom lens, 16 elements, 4.637 to 107.573 mm, f/2.9 to 5.41. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d8, d14, d15, d24, d28, d30
    1: (4.6372, 2.90309, 42.2149, 0.5323, 31.053, 3.0, 8.5033, 7.5831, 0.91667),
    2: (22.1319, 3.53224, None, 24.369, 6.5733, 1.9555, 12.0958, 16.2375, 0.910481),
    3: (107.5734, 5.41392, None, 40.8201, 2.0424, 0.0, 34.1437, 7.5698, 0.470216),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    9: (0.0, 1.52329e-04, -3.63781e-06, 5.69081e-08, -5.40762e-10, 2.06397e-12, 0.0, 0.0),
    10: (-0.121767, 1.44503e-04, 5.94662e-07, -2.13992e-07, 9.91029e-09, -1.64082e-10, 0.0, 0.0),
    17: (0.0, -6.59273e-05, 3.95252e-08, -1.12415e-07, 6.62729e-09, 1.50793e-10, -1.79226e-11, 2.59787e-13),
}  # fmt: skip


def rows(d8, d14, d15, d24, d28, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (109.64, 1.25, (1.90366, 31.3)),  # 1
        (46.695, 0.01, (1.56732, 42.8)),
        (46.695, 3.901, (1.48749, 70.4)),
        (304.541, 0.15, None),
        (53.097, 3.651, (1.497, 81.6)),  # 5
        (INF, 0.15, None),
        (39.66, 3.019, (1.618, 63.4)),
        (101.975, d8, None),
        (5000.0, 1.2, (1.8047, 41)),
        (7.128, 4.637, None),  # 10
        (-23.779, 0.7, (1.7725, 49.6)),
        (24.252, 0.085, None),
        (16.496, 2.09, (1.92286, 20.9)),
        (-244.766, d14, None),
        (INF, d15, None),  # 15: stop
        (INF, 1.2, None),
        (14.165, 1.772, (1.58332, 59.1)),
        (-64.376, 4.254, None),
        (21.592, 1.536, (1.60311, 60.7)),
        (-29.17, 0.01, (1.56732, 42.8)),  # 20
        (-29.17, 0.7, (1.8061, 33.3)),
        (14.091, 0.552, None),
        (94.8, 1.375, (1.497, 81.6)),
        (-16.813, d24, None),
        (20.202, 2.163, (1.60311, 60.7)),  # 25
        (-24.284, 0.01, (1.56732, 42.8)),
        (-24.284, 0.6, (1.71736, 29.5)),
        (-131.651, d28, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8339501B2/embodiment-11")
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
