"""US8885265B2/embodiment-8: zoom lens, 6 elements, 5.207 to 19.296 mm, f/3.18 to 6.8. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14
    1: (5.2066, 3.17572, 37.3449, 11.7411, 3.7176, 3.1878, 0.421949),
    2: (10.0505, 4.48077, None, 4.6022, 8.795, 2.5819, 0.402021),
    3: (19.2959, 6.79518, None, 0.5, 16.7944, 3.011, 0.383503),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -1.17112e-04, 2.37957e-05, -1.22796e-05, 2.21716e-06, -2.05357e-07, 9.41647e-09, -1.65687e-10),
    4: (0.0, -5.27621e-04, -2.25926e-05, 1.36457e-06, -1.80739e-07, 7.12765e-09, 0.0, 0.0),
    9: (0.0, -4.8288e-03, 9.2157e-05, -2.11066e-04, 3.04428e-05, -2.65326e-07, 0.0, 0.0),
    11: (0.0, 4.38921e-04, -5.78879e-05, 7.93736e-06, -3.54399e-07, 5.96978e-09, 0.0, 0.0),
    12: (0.0, 9.02012e-04, -1.28252e-04, 1.38821e-05, -5.94293e-07, 9.68741e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (111.4066, 0.1, (1.72916, 54.7)),  # 1
        (5.0772, 1.3898, None),
        (7.9114, 1.5128, (1.6069, 27)),
        (19.4565, d4, None),
        (INF, -0.2, None),  # 5: stop
        (4.2019, 1.6906, (1.72916, 54.7)),
        (-6.2509, 0.4, (1.62004, 36.3)),
        (15.7302, 0.4516, None),
        (7.2946, 0.8009, (1.6069, 27)),
        (3.6597, d10, None),  # 10
        (84.4996, 1.5476, (1.52996, 55.8)),
        (-12.0426, d12, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8885265B2/embodiment-8")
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
