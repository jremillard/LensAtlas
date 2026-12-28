"""US9219864B2/embodiment-3: zoom lens, 14 elements, 9.5 to 17.52 mm, f/4.64 to 5.55. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d10, d12, d21, d23, d26
    1: (9.5, 4.64, 55.17, 29.73, 1.84, 1.36, 4.71, 38.0),
    2: (14.52, 5.21, 43.26, 10.89, 1.46, 2.28, 4.19, 47.58),
    3: (19.7, 5.8, 34.74, 1.43, 1.1, 3.65, 3.19, 56.42),
    4: (11.59, 4.88, 49.68, 19.99, 1.67, 1.6, 4.64, 42.24),
    5: (17.52, 5.55, 37.95, 4.71, 1.25, 3.08, 3.61, 52.74),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.475949, -8.83418e-06, -2.62348e-09, -6.11182e-11, 1.11613e-13, -1.08535e-16),
    26: (0.0, 8.6932e-06, -5.05138e-08, 2.89866e-09, -5.15025e-11, 3.9515e-13),
}  # fmt: skip


def rows(d10, d12, d21, d23, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (52.396, 1.7, (1.72916, 54.7)),  # 1
        (31.391, 0.5, None),
        (31.434, 3.0, (1.52996, 55.8)),
        (19.441, 20.0, None),
        (75.91, 1.0, (1.883, 40.8)),  # 5
        (14.489, 8.32, None),
        (-22.575, 1.0, (1.59522, 67.7)),
        (231.982, 0.15, None),
        (64.13, 3.98, (1.72047, 34.7)),
        (-32.388, d10, None),  # 10
        (-64.356, 1.87, (1.48749, 70.2)),
        (-26.659, d12, None),
        (24.225, 0.5, (1.91082, 35.3)),
        (11.816, 3.31, (1.60342, 38)),
        (-165.873, 1.94, None),  # 15
        (INF, 6.87, None),  # 16: stop
        (-12.779, 0.5, (1.883, 40.8)),
        (14.863, 3.88, (1.64769, 33.8)),
        (-14.534, 0.1, None),
        (23.873, 3.94, (1.43875, 94.9)),  # 20
        (-14.243, d21, None),
        (-184.591, 0.7, (1.91082, 35.3)),
        (56.934, d23, None),
        (54.627, 0.7, (1.91082, 35.3)),
        (15.84, 4.36, (1.55332, 71.7)),  # 25
        (-33.715, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9219864B2/embodiment-3")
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
