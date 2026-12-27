"""US9019622B2/example-2: zoom lens, 13 elements, 4.407 to 176.3 mm, f/2.9 to 6.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d20, d23, d27
    1: (4.4075, 2.89643, 44.15746, 0.90012, 34.0504, 7.19867, 5.72495, 0.530021),
    2: (15.7, 3.94568, None, 21.69453, 12.025, 7.65855, 15.19748, 0.530065),
    3: (47.60001, 4.74158, None, 43.46351, 5.16835, 5.82774, 23.65739, 0.530134),
    4: (176.30006, 6.03502, None, 57.97998, 1.84997, 34.38309, 3.04053, 0.53087),
}

ASPHERES = {  # surface: K, A4, A6
    14: (-0.7992, 2.04962e-05, 0.0),
    15: (0.0, 8.40989e-05, -3.91763e-07),
}  # fmt: skip


def rows(d5, d12, d20, d23, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (73.7491, 1.8, (1.91082, 35.25)),  # 1
        (47.1251, 6.0, (1.437, 95)),
        (-279.6405, 0.2, None),
        (43.6242, 3.8, (1.49782, 82.57)),
        (204.4046, d5, None),  # 5
        (206.9524, 1.1, (1.90265, 35.73)),
        (8.1853, 4.5, None),
        (-42.0468, 0.9, (1.788, 47.35)),
        (44.8258, 0.2, None),
        (14.8008, 4.6, (1.80518, 25.45)),  # 10
        (-13.4995, 1.0, (1.883, 40.66)),
        (42.6389, d12, None),
        (INF, 0.75, None),  # 13: stop
        (10.5856, 2.3, (1.59201, 67.05)),
        (-31.9516, 0.2, None),  # 15
        (8.3719, 2.4, (1.49782, 82.57)),
        (366.3843, 1.0, (1.834, 37.18)),
        (6.8715, 1.4, None),
        (-22.1431, 1.5, (1.49782, 82.57)),
        (-12.8809, d20, None),  # 20
        (16.4211, 1.8, (1.58913, 61.22)),
        (-247.3838, 0.8, (1.80518, 25.45)),
        (64.4981, d23, None),
        (INF, 0.21, (1.5168, 63.88)),
        (INF, 0.39, None),  # 25
        (INF, 0.5, (1.5168, 63.88)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9019622B2/example-2")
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
