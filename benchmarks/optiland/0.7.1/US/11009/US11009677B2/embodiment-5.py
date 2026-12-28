"""US11009677B2/embodiment-5: zoom lens, 13 elements, 5.3 to 116.24 mm, f/1.65 to 3.71. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d21, d23
    1: (5.3, 1.65, 37.02, 0.6, 32.91, 7.4, 2.28, 2.59),
    2: (42.11, 3.3, 5.43, 26.29, 7.22, 1.99, 7.39, 2.88),
    3: (116.24, 3.71, 1.97, 32.72, 0.8, 0.6, 2.18, 9.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-1.00022, 3.53051e-05, -1.5645e-08, 1.22554e-09, 2.84487e-12),
    16: (0.0, -3.97087e-05, 3.01712e-07, 0.0, 0.0),
    20: (-1.01598, -2.00732e-05, 5.16624e-06, -2.87861e-07, 7.18814e-09),
    21: (-4933.94, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d21, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (64.793, 1.5, (1.85478, 24.8)),  # 1
        (32.157, 7.07, (1.497, 81.5)),
        (8505.273, 0.15, None),
        (34.163, 4.35, (1.83481, 42.7)),
        (135.413, d5, None),  # 5
        (75.847, 0.9, (1.91082, 35.3)),
        (8.994, 5.22, None),
        (-97.809, 0.7, (1.7725, 49.6)),
        (66.752, 1.46, None),
        (-28.734, 0.65, (1.7725, 49.6)),  # 10
        (40.867, 0.15, None),
        (24.68, 2.2, (1.95906, 17.5)),
        (-138.158, d13, None),
        (INF, d14, None),  # 14: stop
        (11.179, 5.44, (1.6935, 53.2)),  # 15
        (71.548, 4.97, None),
        (18.513, 0.6, (1.85478, 24.8)),
        (6.163, 3.1, (1.48749, 70.2)),
        (12.264, 0.86, None),
        (7.247, 2.77, (1.58313, 59.4)),  # 20
        (274.136, d21, None),
        (-73.757, 0.5, (1.83481, 42.7)),
        (11.592, d23, None),
        (15.883, 2.59, (1.60342, 38)),
        (-22.174, 3.16, None),  # 25
        (INF, 1.72, (1.514, 70)),
        (INF, 2.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11009677B2/embodiment-5")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
