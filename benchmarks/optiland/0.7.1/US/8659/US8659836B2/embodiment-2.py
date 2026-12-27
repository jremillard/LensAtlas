"""US8659836B2/embodiment-2: zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (14.4901, 3.64076, 40.6357, 15.912, 3.2454, 5.8772, 14.199361),
    2: (24.2341, 5.30527, None, 6.4096, 7.488, 7.2771, 14.199328),
    3: (40.5302, 5.82452, None, 0.6, 14.3989, 8.8806, 14.198705),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0, 6.26882e-07, 0.0, 0.0),
    2: (0.0, -2.47547e-05, -1.64327e-08, 1.05474e-08, 8.38196e-12),
    3: (0.0, -1.78469e-05, 4.41019e-07, 1.82468e-08, -1.91455e-10),
    4: (0.0, 0.0, 1.21046e-06, 0.0, 0.0),
    7: (0.0, -3.67035e-05, -5.94349e-07, 2.45494e-08, -2.33458e-09),
    8: (0.0, 5.44152e-05, -8.15313e-07, 1.64795e-08, -2.33158e-09),
    15: (0.0, -2.69217e-04, 1.25948e-08, -1.18318e-08, 7.53838e-10),
    16: (0.0, -2.56635e-04, -2.92627e-06, 0.0, 0.0),
    17: (0.0, 4.68375e-05, -1.22112e-07, 0.0, 0.0),
    18: (0.0, -8.52266e-06, 3.86937e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (15.944, 0.8, (1.854, 40.4)),  # 1
        (9.1866, 5.457, None),
        (-16.5656, 0.6, (1.587, 59.6)),
        (77.7732, 0.2, None),
        (18.2066, 1.1876, (2.00272, 19.3)),  # 5
        (27.7081, d6, None),
        (11.6323, 1.8726, (1.7555, 45.6)),
        (109.1373, 1.1108, None),
        (INF, 2.0, None),  # 9: stop
        (20.7438, 0.4, (1.90366, 31.3)),  # 10
        (7.4926, 2.9176, (1.497, 81.6)),
        (-28.9866, 0.5, None),
        (29.3626, 1.3, (1.56732, 42.8)),
        (-117.0741, d14, None),
        (39.8674, 0.4, (1.81, 41)),  # 15
        (9.102, d16, None),
        (62.2722, 3.5897, (1.7555, 45.6)),
        (-36.3438, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8659836B2/embodiment-2")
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
