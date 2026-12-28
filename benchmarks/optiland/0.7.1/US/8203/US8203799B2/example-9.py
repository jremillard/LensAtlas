"""US8203799B2/example-9: zoom lens, 12 elements, 5.025 to 47.897 mm, f/2.91 to 5.95. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d3, d11, d17, d19
    1: (5.02526, 2.9056, 41.3, 0.2478, 11.11782, 5.56475, 1.8),
    2: (14.48273, 3.9846, 14.8, 6.73631, 4.3209, 6.02679, 6.37278),
    3: (47.89662, 5.95, 4.6, 12.97844, 0.7, 18.97111, 2.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.1969e-05, 2.0606e-07, -5.2198e-09, 3.9225e-11),
    6: (143.8251, 2.0897e-04, 8.2434e-06, -1.8399e-06, 1.0612e-07),
    7: (0.0, -3.4226e-03, 0.0, 0.0, 0.0),
    9: (-17.2097, 2.1402e-03, -1.6869e-04, 8.8842e-06, -2.1293e-07),
    13: (-0.0886, -1.0826e-03, 2.531e-05, -9.8053e-06, 6.5783e-07),
    14: (-15.2991, -2.1691e-04, 5.9357e-05, -1.2317e-05, 1.0601e-06),
    20: (0.0, -1.2881e-03, 1.4919e-04, -5.8995e-06, 9.344e-08),
}  # fmt: skip


def rows(d3, d11, d17, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (16.0356, 0.8, (1.94595, 17.98)),  # 1
        (12.6897, 3.2, (1.62263, 58.16)),
        (-250.1962, d3, None),
        (136.5974, 0.75, (1.883, 40.76)),
        (5.0272, 2.4, None),  # 5
        (-48.0566, 0.6, (1.53071, 55.69)),
        (4.5057, 0.6, (1.63387, 23.38)),
        (10.0, 0.6, (1.53071, 55.69)),
        (8.9701, 0.1, None),
        (8.1257, 1.3931, (1.8081, 22.76)),  # 10
        (15.9797, d11, None),
        (INF, -0.3, None),  # 12: stop
        (4.6836, 1.6, (1.58313, 59.38)),
        (-12.8138, 0.1, None),
        (4.6438, 1.25, (1.6968, 55.53)),  # 15
        (10.2789, 0.3, (2.00069, 25.46)),
        (3.0745, d17, None),
        (12.5595, 1.4, (1.6968, 55.53)),
        (33.4445, d19, None),
        (-506.3573, 1.5, (1.53071, 55.69)),  # 20
        (-17.2681, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5565, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8203799B2/example-9")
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
