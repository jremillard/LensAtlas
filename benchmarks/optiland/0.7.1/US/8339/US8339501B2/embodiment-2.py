"""US8339501B2/embodiment-2: zoom lens, 18 elements, 4.635 to 106.167 mm, f/2.9 to 5.4. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d8, d16, d17, d26, d30, d32
    1: (4.6354, 2.90109, 42.2474, 0.5323, 30.4721, 3.0, 8.0784, 7.9246, 0.902946),
    2: (21.9723, 3.62194, None, 24.369, 7.0851, 1.9555, 13.2978, 15.8473, 0.901116),
    3: (106.167, 5.39936, None, 40.8201, 2.0424, 0.0, 33.9457, 8.2845, 0.856994),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    9: (0.0, 1.92281e-04, -4.38768e-06, 6.19331e-08, -5.38323e-10, 1.99361e-12, 0.0, 0.0),
    10: (0.0581002, 1.30724e-04, -3.47611e-07, -2.18393e-07, 8.34604e-09, -1.51391e-10, 0.0, 0.0),
    19: (0.0, -7.27276e-05, 2.36358e-07, 5.49604e-09, -4.41183e-10, -8.74528e-12, -1.14363e-13, 1.02006e-14),
}  # fmt: skip


def rows(d8, d16, d17, d26, d30, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (107.235, 1.25, (1.90366, 31.3)),  # 1
        (48.053, 0.01, (1.56732, 42.8)),
        (48.053, 3.798, (1.497, 81.6)),
        (302.948, 0.15, None),
        (54.791, 3.651, (1.497, 81.6)),  # 5
        (1311.148, 0.15, None),
        (39.307, 3.019, (1.618, 63.4)),
        (99.999, d8, None),
        (5000.0, 1.2, (1.8047, 41)),
        (7.362, 4.637, None),  # 10
        (-21.172, 0.7, (1.7725, 49.6)),
        (25.975, 0.01, (1.56732, 42.8)),
        (25.975, 1.225, (1.94595, 18)),
        (72.482, 0.16, None),
        (20.668, 1.484, (1.92286, 20.9)),  # 15
        (87.788, d16, None),
        (INF, d17, None),  # 17: stop
        (INF, 1.2, None),
        (14.645, 1.772, (1.58332, 59.1)),
        (-54.553, 4.254, None),  # 20
        (20.589, 1.536, (1.60311, 60.7)),
        (-27.819, 0.01, (1.56732, 42.8)),
        (-27.819, 0.7, (1.8061, 33.3)),
        (14.188, 0.552, None),
        (119.994, 1.375, (1.497, 81.6)),  # 25
        (-17.321, d26, None),
        (20.411, 2.163, (1.60311, 60.7)),
        (-25.371, 0.01, (1.56732, 42.8)),
        (-25.371, 0.6, (1.71736, 29.5)),
        (-143.247, d30, None),  # 30
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8339501B2/embodiment-2")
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
