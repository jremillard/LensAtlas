"""US12461350B2/example-6: zoom lens, 12 elements, 14.42 to 29.1 mm, f/4.11 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d8, d14, d19, d21, d23
    1: (14.42, 4.112, 57.894, 32.7, 3.3, 2.0, 8.629, 14.999489),
    2: (20.0, 4.109, None, 15.803, 3.278, 2.984, 4.993, 23.316874),
    3: (29.1, 4.103, None, 1.5, 3.381, 4.722, 3.918, 30.781899),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 4.53e-08, 2.82e-08, -1.17e-10, 1.3e-13, 0.0),
    4: (-1.0, 2.73e-05, -2.5e-08, 4.4e-10, -1.16e-12, 2.22e-15),
    17: (0.0, 5.55e-05, 1.14e-07, 2.67e-09, -2.49e-11, 0.0),
    23: (0.0, 3.06e-05, 2.73e-08, -4.72e-11, 7.08e-13, 0.0),
}  # fmt: skip


def rows(d8, d14, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (89.9442, 3.0, (1.6937, 53.32)),  # 1
        (15.8849, 5.141, None),
        (30.8741, 2.9, (1.6937, 53.32)),
        (22.7553, 12.325, None),
        (-38.9239, 1.9, (1.49782, 82.57)),  # 5
        (42.3247, 0.1, None),
        (48.8462, 6.06, (1.67133, 40.29)),
        (-65.3473, d8, None),
        (20.482, 4.147, (1.63054, 58.44)),
        (153.843, 2.64, None),  # 10
        (18.2921, 1.2, (1.883, 40.66)),
        (9.0271, 4.552, (1.52806, 60.56)),
        (142.1126, 2.5, None),
        (INF, d14, None),  # 14: stop
        (-566.9709, 1.1, (1.816, 46.59)),  # 15
        (15.5095, 3.515, (1.49782, 82.57)),
        (-499.1588, 0.815, None),
        (32.5606, 6.07, (1.49782, 82.57)),
        (-13.3024, d19, None),
        (-20.219, 1.0, (1.55016, 63.07)),  # 20
        (49.7171, d21, None),
        (-64.4158, 1.2, (1.5168, 63.88)),
        (-54.8198, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12461350B2/example-6")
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
