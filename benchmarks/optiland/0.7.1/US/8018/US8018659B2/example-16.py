"""US8018659B2/example-16: zoom lens, 11 elements, 6.049 to 29.955 mm, f/3.95 to 4.67. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d7, d12, d15, d18
    1: (6.04854, 3.95, 36.8, 0.60676, 9.63307, 5.10636, 4.37904),
    2: (13.53462, 4.252, 16.1, 5.42276, 4.7911, 3.0357, 6.4601),
    3: (29.95479, 4.6745, 7.2, 8.8387, 1.40123, 1.28066, 8.20476),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0562, -1.0635e-04, -3.3073e-07, -3.5038e-09),
    6: (0.6015, -3.1085e-04, 3.6175e-06, -1.5913e-08),
    14: (0.0653, -2.9532e-04, -3.6675e-06, 2.7757e-07),
    16: (-0.0724, -3.3421e-04, 5.5697e-06, -4.4877e-07),
    19: (0.0658, 5.3557e-04, -1.9173e-05, 1.338e-06),
    21: (-0.0668, -7.2957e-04, -1.1862e-05, -1.0182e-06),
}  # fmt: skip


def rows(d7, d12, d15, d18):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (26.3279, 1.0, (2.14352, 17.77)),  # 1
        (14.5172, 1.8, None),
        (INF, 9.5, (2.14352, 17.77)),
        (INF, 0.2, None),
        (11.2902, 3.1, (1.7432, 49.34)),  # 5
        (-40.1582, 0.1, (1.63494, 23.22)),
        (-55.992, d7, None),
        (-53.2497, 0.5, (1.83481, 42.71)),
        (6.4066, 1.0, None),
        (-8.969, 0.5, (1.8061, 40.92)),  # 10
        (5.7354, 1.4, (1.8081, 22.76)),
        (-89.8331, d12, None),
        (INF, 0.8, None),  # 13: stop
        (9.6873, 1.5, (1.51633, 64.14)),
        (-40.268, d15, None),  # 15
        (22.9449, 1.8, (1.7432, 49.34)),
        (-8.4669, 0.5, (1.8081, 22.76)),
        (-12.398, d18, None),
        (-11.2318, 0.6, (2.14352, 17.77)),
        (89.5111, 5.7315, None),  # 20
        (5.398, 2.2, (1.48749, 70.23)),
        (8.267, 2.45578, None),
        (INF, 0.8, (1.51633, 64.14)),
        (INF, 0.7994, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8018659B2/example-16")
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
