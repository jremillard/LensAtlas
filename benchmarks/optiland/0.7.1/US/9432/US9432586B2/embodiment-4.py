"""US9432586B2/embodiment-4: zoom lens, 9 elements, 14.489 to 40.534 mm, f/3.64 to 5.82. Optiland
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
    1: (14.4894, 3.6403, 40.077, 22.7454, 1.7859, 7.2752, 14.200552),
    2: (24.2343, 5.40923, None, 8.8881, 4.6095, 12.6983, 14.194613),
    3: (40.5337, 5.8248, None, 0.5, 8.4459, 21.3805, 14.19634),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-15.9426, -2.69407e-05, 8.12089e-07, -6.33455e-09, 8.09932e-12),
    4: (-3.0, -3.56912e-05, 7.52623e-07, -8.64942e-09, 3.97406e-12),
    7: (-0.13193, -2.0856e-05, 1.86694e-07, -1.7262e-08, 0.0),
    8: (2.56731, 2.16376e-05, -5.64323e-08, -1.60379e-08, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (59.8721, 0.8, (1.8061, 40.7)),  # 1
        (11.5614, 3.7371, None),
        (61.3516, 1.4, (1.5436, 56)),
        (22.2829, 1.3774, None),
        (19.9812, 1.9699, (1.84666, 23.8)),  # 5
        (43.8218, d6, None),
        (14.5889, 3.0543, (1.80755, 40.9)),
        (-62.1798, 1.7654, None),
        (INF, 2.0464, None),  # 9: stop
        (-26.7639, 0.5, (1.8061, 33.3)),  # 10
        (9.6066, 3.1505, (1.48749, 70.4)),
        (-12.9934, 1.0, None),
        (31.03, 1.5, (1.68223, 49.7)),
        (-311.9428, d14, None),
        (-45.8668, 0.6, (1.6355, 23.9)),  # 15
        (16.9742, d16, None),
        (45.4424, 3.2677, (1.82692, 23.3)),
        (-84.9412, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9432586B2/embodiment-4")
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
