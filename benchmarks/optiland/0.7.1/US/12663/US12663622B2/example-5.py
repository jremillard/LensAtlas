"""US12663622B2/example-5: zoom lens, 18 elements, 16.64 to 28.86 mm, f/4.14 to 5.61. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d8, d21, d25, d29
    1: (16.6403, 4.14052, 53.3628, 22.3901, 3.1934, 8.3106, 15.9008),
    2: (21.1716, 4.76819, None, 15.5696, 2.3055, 8.2756, 23.6383),
    3: (28.8604, 5.6127, None, 6.6595, 1.7003, 11.9317, 29.5125),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.694863, -4.58044e-05, 3.45604e-08, 1.48591e-09, -1.80165e-11, 7.56922e-14, -1.21023e-16),
    4: (-1.0, -1.36862e-05, -2.37671e-07, 1.0427e-08, -1.38773e-10, 7.83286e-13, -1.70391e-15),
    18: (0.0, -5.95627e-05, 1.08609e-07, -3.00988e-09, 5.14408e-11, 0.0, 0.0),
    19: (0.0, -3.42969e-06, -8.15414e-08, -2.42088e-09, 1.33291e-11, -1.09981e-13, 0.0),
}  # fmt: skip


def rows(d8, d21, d25, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (34.9285, 1.5, (1.8042, 46.5)),  # 1
        (15.4654, 6.9318, None),
        (21.9649, 3.4, (1.5338, 55.6)),
        (10.4508, 8.5927, None),
        (-47.6665, 1.2, (1.59283, 68.6)),  # 5
        (63.8417, 0.2849, None),
        (32.7217, 4.9584, (1.68897, 32.7)),
        (-70.6574, d8, None),
        (INF, 1.4, None),  # 9: stop
        (17.0122, 1.5, (1.78037, 49.3)),  # 10
        (7.8484, 0.01, (1.56732, 42.8)),
        (7.8484, 6.5651, (1.70032, 38.2)),
        (-23.6235, 0.6914, None),
        (-18.3178, 0.6, (2.001, 29.1)),
        (15.309, 0.01, (1.56732, 42.8)),  # 15
        (15.309, 3.1447, (1.497, 81.6)),
        (-37.1009, 0.2, None),
        (69.2416, 7.0, (1.55332, 71.7)),
        (-13.9343, 0.2, None),
        (-121.5772, 1.97, (1.81076, 21.2)),  # 20
        (-47.6826, d21, None),
        (57.7031, 4.0235, (1.94595, 18)),
        (-36.4657, 0.01, (1.56732, 42.8)),
        (-36.4657, 0.6, (1.92119, 24)),
        (21.5789, d25, None),  # 25
        (-48.3484, 4.473, (1.497, 81.6)),
        (-14.797, 0.01, (1.56732, 42.8)),
        (-14.797, 1.2, (1.73051, 42.8)),
        (-42.7895, d29, None),
        (INF, 2.1, (1.5168, 64.2)),  # 30
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12663622B2/example-5")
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
