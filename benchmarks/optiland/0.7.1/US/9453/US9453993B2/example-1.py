"""US9453993B2/example-1: zoom lens, 19 elements, 9.47 to 133.871 mm, f/4.12 to 5.78. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d13, d16, d28, d31
    1: (9.47002, 4.12, 41.95497, 2.1, 24.77744, 5.18928, 2.25, 1.86861, 14.049289),
    2: (17.83631, 5.24, None, 12.15693, 16.39929, 3.23115, 4.20813, 12.02032, 14.049165),
    3: (60.50026, 5.77, None, 36.10717, 5.66327, 4.53928, 2.9, 28.599, 14.048954),
    4: (90.50043, 5.77, None, 41.7721, 3.74451, 3.63928, 3.8, 32.29005, 14.048841),
    5: (133.87072, 5.78, None, 46.27797, 2.2, 1.8, 5.63928, 33.6662, 14.048991),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (10.0, 3.95289e-05, -2.04622e-07, -4.81392e-09, 9.83575e-11, -5.8888e-13),
    28: (0.0, -5.59168e-05, -2.20298e-07, 3.87818e-10, 1.16318e-11, 0.0),
    31: (0.0, 2.6593e-05, 7.69228e-08, -1.34346e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d13, d16, d28, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (165.4019, 1.635, (1.90265, 35.73)),  # 1
        (41.8893, 9.256, (1.49782, 82.57)),
        (-178.4364, 0.1, None),
        (42.843, 5.114, (1.72916, 54.61)),
        (515.0653, d5, None),  # 5
        (500.0, 1.0, (1.85135, 40.1)),
        (9.0059, 4.2479, None),
        (-16.6413, 1.0, (1.883, 40.66)),
        (50.8442, 0.7538, None),
        (32.1419, 3.0566, (1.80809, 22.74)),  # 10
        (-18.1056, 1.0, (1.883, 40.66)),
        (-29.3627, d12, None),
        (INF, d13, None),  # 13: stop
        (27.1583, 1.0, (1.883, 40.66)),
        (14.3033, 3.4259, (1.59319, 67.9)),  # 15
        (-43.0421, d16, None),
        (12.5, 8.2427, (1.67003, 47.14)),
        (-79.2339, 1.0, (1.883, 40.66)),
        (11.4345, 2.0, None),
        (18.9834, 3.3397, (1.5186, 69.89)),  # 20
        (-12.4126, 1.0, (1.85026, 32.35)),
        (-22.7118, 1.5, None),
        (-46.2616, 1.0, (1.90265, 35.73)),
        (11.4391, 3.5033, (1.58144, 40.98)),
        (-30.787, 0.1, None),  # 25
        (28.7953, 5.0986, (1.58144, 40.98)),
        (-8.8012, 1.0, (1.8208, 42.71)),
        (-35.2149, d28, None),
        (-40.0, 1.6432, (1.49782, 82.57)),
        (-19.4318, 1.0, (1.83441, 37.28)),  # 30
        (-22.7996, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9453993B2/example-1")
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
