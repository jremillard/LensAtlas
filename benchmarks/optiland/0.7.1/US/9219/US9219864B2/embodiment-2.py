"""US9219864B2/embodiment-2: zoom lens, 14 elements, 11.3 to 17.46 mm, f/4.64 to 5.63. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d10, d26
    1: (11.3, 4.64, 50.4, 17.02, 35.33),
    2: (14.5, 5.16, 43.29, 7.59, 41.34),
    3: (17.46, 5.63, 38.04, 1.95, 46.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.475949, -1.67479e-05, -5.40616e-08, -8.20153e-11, -3.06075e-13, 2.34339e-16),
    26: (0.0, 2.0827e-05, 5.31382e-08, 2.40645e-09, -3.84097e-11, 3.69188e-13),
}  # fmt: skip


def rows(d10, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (35.862, 1.5, (1.713, 53.9)),  # 1
        (23.31, 0.5, None),
        (23.414, 3.0, (1.52996, 55.8)),
        (14.722, 12.57, None),
        (123.956, 0.85, (1.7725, 49.6)),  # 5
        (11.755, 7.12, None),
        (-18.676, 0.86, (1.497, 81.5)),
        (-48.359, 0.15, None),
        (38.936, 3.16, (1.72047, 34.7)),
        (-57.611, d10, None),  # 10
        (-77.867, 1.88, (1.51633, 64.1)),
        (-28.186, 2.0, None),
        (35.793, 0.5, (1.91082, 35.3)),
        (10.747, 3.5, (1.60342, 38)),
        (-127.874, 2.65, None),  # 15
        (INF, 5.25, None),  # 16: stop
        (-43.766, 0.5, (1.83481, 42.7)),
        (15.565, 3.61, (1.64769, 33.8)),
        (-36.147, 0.1, None),
        (19.132, 4.54, (1.43875, 94.9)),  # 20
        (-21.137, 1.36, None),
        (70.757, 0.7, (1.91082, 35.3)),
        (39.269, 5.44, None),
        (980.927, 0.7, (1.91082, 35.3)),
        (18.36, 5.37, (1.55332, 71.7)),  # 25
        (-23.613, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9219864B2/embodiment-2")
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
