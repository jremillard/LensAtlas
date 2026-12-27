"""US8446520B2/embodiment-2: zoom lens, 8 elements, 4.659 to 10.337 mm, f/2.48 to 3.39. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d8, d14, d16, d18
    1: (4.6594, 2.48, 48.6081, 20.5602, 4.6413, 4.3469, 2.5938, 0.880111),
    2: (6.9418, 2.84, None, 8.4927, 4.2277, 5.5163, 3.7647, 0.883599),
    3: (10.3371, 3.39, None, 1.5, 2.9, 8.1536, 5.0428, 0.85886),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.90619, 3.22023e-04, -1.23588e-06, 8.6436e-09, -3.70529e-12, 0.0),
    3: (0.0, -1.46549e-05, 1.71224e-07, 0.0, 0.0, 0.0),
    5: (-0.576319, -5.22325e-06, -4.56173e-06, 4.04842e-07, -1.50861e-08, 0.0),
    10: (0.0, -3.51812e-04, 1.11646e-05, -1.26405e-06, 4.22889e-08, 0.0),
    16: (0.0, 9.2393e-05, 2.18939e-05, -2.29808e-06, 9.53998e-08, -1.47284e-09),
}  # fmt: skip


def rows(d4, d8, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (248.891, 1.85, (1.68966, 53)),  # 1
        (7.266, 5.724, None),
        (16.572, 1.55, (1.99537, 20.7)),
        (22.766, d4, None),
        (10.284, 1.424, (1.8047, 41)),  # 5
        (-43.928, 0.699, None),
        (-59.566, 0.8, (1.8061, 33.3)),
        (11.223, d8, None),
        (INF, 0.3, None),  # 9: stop
        (10.087, 2.65, (1.68863, 52.8)),  # 10
        (-29.303, 0.3, None),
        (15.18, 1.54, (1.883, 40.8)),
        (-10.531, 0.4, (1.72825, 28.3)),
        (6.046, d14, None),
        (11.5, 2.3, (1.51443, 63.3)),  # 15
        (-116.955, d16, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8446520B2/embodiment-2")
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
