"""US9052496B2/example-5: zoom lens, 13 elements, 12.247 to 117.558 mm, f/3.9 to 6.2. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d20, d22
    1: (12.247, 3.9, 42.65, 0.8, 23.989, 5.681, 1.805, 3.635),
    2: (34.012, 5.5, None, 17.145, 11.463, 2.5, 4.571, 15.881),
    3: (117.558, 6.2, None, 41.211, 1.0, 1.3, 7.524, 19.876),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 3.2975e-05, -2.4885e-07, -2.8015e-10, 9.9466e-12, 0.0),
    9: (0.0, 3.1839e-05, -2.4455e-07, -2.1269e-10, 1.2027e-11, 0.0),
    13: (0.0, -1.111e-05, 1.5011e-07, 3.302e-09, 1.2366e-10, -1.3832e-12),
    14: (0.0, 3.1731e-05, 5.7923e-10, -3.8555e-09, 2.7644e-10, -3.1016e-12),
    21: (0.0, -3.975e-05, -2.2106e-06, 4.9317e-08, -6.7258e-10, 0.0),
    22: (0.0, -6.6102e-05, -2.404e-06, 4.7775e-09, -4.3615e-11, 0.0),
    23: (0.0, -6.6622e-06, 5.3253e-08, -3.0833e-10, 5.9212e-13, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d20, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (46.276, 1.4, (2.0033, 28.27)),  # 1
        (35.701, 6.7, (1.497, 81.61)),
        (179.682, 0.1, None),
        (52.522, 3.865, (1.59282, 68.63)),
        (179.421, d5, None),  # 5
        (155.698, 1.2, (1.883, 40.76)),
        (13.5, 5.279, None),
        (-29.049, 1.1, (1.76802, 49.24)),
        (36.852, 1.835, None),
        (32.273, 2.5, (1.92286, 18.9)),  # 10
        (766.965, d11, None),
        (INF, d12, None),  # 12: stop
        (13.941, 3.267, (1.497, 81.54)),
        (215.658, 0.1, None),
        (19.642, 5.647, (1.61293, 37)),  # 15
        (-10.819, 0.8, (1.91082, 35.25)),
        (-27.827, 0.1, None),
        (20.131, 0.8, (1.90366, 31.32)),
        (7.429, 4.323, (1.497, 81.54)),
        (-131.704, d20, None),  # 20
        (-68.343, 1.1, (1.53071, 55.69)),
        (10.73, d22, None),
        (175.465, 5.184, (1.4971, 81.56)),
        (-20.641, 15.363, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9052496B2/example-5")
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
