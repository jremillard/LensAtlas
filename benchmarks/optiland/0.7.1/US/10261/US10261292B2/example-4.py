"""US10261292B2/example-4: zoom lens, 19 elements, 71.8 to 171 mm, f/4.49 to 5.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d13, d18, d33
    1: (71.8, 4.49, 16.75, 3.0, 51.61, 45.980248),
    2: (105.0, 4.49, None, 16.35, 29.73, 54.520463),
    3: (171.0, 5.81, 7.05, 29.63, 2.26, 68.747533),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 1.69021e-06, 5.54096e-12, 7.83798e-13, -6.49343e-16),
    6: (-1.0, -1.58234e-08, -6.5432e-10, 1.68055e-12, -1.66708e-15),
    9: (-1.0, -4.30423e-07, 3.77549e-10, -9.17482e-13, 8.05198e-16),
}  # fmt: skip


def rows(d13, d18, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (70.29, 2.53, (1.58913, 61.22)),  # 1
        (36.5, 0.2, (1.56093, 36.64)),
        (32.34, 13.84, None),
        (49.85, 6.0, (1.78472, 25.64)),
        (160.84, 5.95, None),  # 5
        (-102.97, 0.2, (1.56093, 36.64)),
        (-101.81, 1.8, (1.801, 34.92)),
        (181.76, 2.1, None),
        (63.72, 7.0, (1.62299, 58.12)),
        (-118.25, 0.1, None),  # 10
        (110.6, 1.84, (1.79504, 28.69)),
        (34.5, 7.5, (1.56883, 56)),
        (-1145.44, d13, None),
        (-214.52, 1.45, (1.6968, 55.52)),
        (48.73, 4.5, (1.80809, 22.74)),  # 15
        (128.2, 1.8, None),
        (-105.54, 1.45, (1.59319, 67.9)),
        (127.16, d18, None),
        (INF, 1.5, None),  # 19: stop
        (53.73, 4.0, (1.49782, 82.57)),  # 20
        (-87.39, 0.1, None),
        (46.05, 5.0, (1.49782, 82.57)),
        (-67.33, 1.41, (1.902, 25.26)),
        (218.68, 16.82, None),
        (63.38, 4.5, (1.902, 25.26)),  # 25
        (-46.65, 1.5, (1.741, 52.76)),
        (106.75, 5.03, None),
        (-215.29, 1.5, (2.00069, 25.46)),
        (42.88, 4.93, None),
        (74.24, 4.5, (1.85026, 32.35)),  # 30
        (-76.5, 9.75, None),
        (-28.93, 1.41, (1.79504, 28.69)),
        (-56.04, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10261292B2/example-4")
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
