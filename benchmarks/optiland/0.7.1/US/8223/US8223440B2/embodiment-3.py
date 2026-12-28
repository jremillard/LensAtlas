"""US8223440B2/embodiment-3: zoom lens, 24 elements, 7 to 140 mm, f/1.9 to 2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 27

POSITIONS = {  # focal length, F-number, half field, d14, d23, d26
    1: (7.0, 1.9, 38.16, 0.96, 40.45, 8.65),
    2: (17.5, 1.9, 17.45, 21.96, 15.87, 12.24),
    3: (35.0, 1.9, 8.93, 31.72, 5.2, 13.15),
    4: (63.0, 1.9, 4.99, 37.19, 2.0, 10.88),
    5: (140.0, 2.43, 2.25, 41.38, 7.23, 1.46),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    15: (-498.064, 8.91291e-06, 3.14859e-05, 1.8733e-06, -3.27331e-07, 9.07873e-10, -1.4537e-09, 4.4993e-10, -1.93067e-11, -8.01597e-13, 4.8491e-14),
}  # fmt: skip


def rows(d14, d23, d26):
    """Surfaces 1 to 47: radius, thickness, (index, Abbe number)."""
    return [
        (-156.71, 2.0, (1.72047, 34.7)),  # 1
        (126.311, 3.19, None),
        (148.734, 5.82, (1.43875, 95)),
        (567.137, 0.4, None),
        (276.593, 2.0, (2.10446, 17.1)),  # 5
        (116.332, 0.0, None),
        (116.332, 16.37, (1.497, 81.5)),
        (-110.799, 8.99, None),
        (155.999, 5.15, (1.5924, 68.3)),
        (626.005, 0.15, None),  # 10
        (121.931, 10.16, (1.7, 48.1)),
        (-263.541, 0.15, None),
        (49.218, 6.2, (1.83481, 42.7)),
        (85.248, d14, None),
        (143.379, 1.0, (1.883, 40.8)),  # 15
        (14.99, 5.56, None),
        (-67.291, 7.22, (1.80809, 22.8)),
        (-12.199, 0.75, (1.883, 40.8)),
        (28.461, 0.6, None),
        (23.739, 5.13, (1.6398, 34.5)),  # 20
        (-36.481, 2.69, None),
        (-16.019, 0.75, (1.816, 46.6)),
        (-24.425, d23, None),
        (-20.647, 0.75, (1.755, 52.3)),
        (154.228, 2.93, (1.84649, 23.9)),  # 25
        (-78.885, d26, None),
        (INF, 1.34, None),  # 27: stop
        (538.417, 4.44, (1.67003, 47.2)),
        (-31.174, 0.2, None),
        (62.452, 3.88, (1.50127, 56.5)),  # 30
        (-226.896, 0.15, None),
        (125.628, 5.71, (1.50127, 56.5)),
        (-29.646, 1.2, (1.883, 40.8)),
        (-1686.338, 46.64, None),
        (57.525, 7.01, (1.51633, 64.1)),  # 35
        (-38.749, 0.47, None),
        (-69.664, 1.4, (1.834, 37.2)),
        (20.495, 7.23, (1.48749, 70.2)),
        (227.801, 0.61, None),
        (37.446, 5.48, (1.50127, 56.5)),  # 40
        (-38.416, 1.4, (1.83481, 42.7)),
        (-103.245, 0.15, None),
        (40.048, 4.54, (1.51633, 64.1)),
        (-97.95, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),  # 45
        (INF, 13.2, (1.51633, 64.2)),
        (INF, 5.79, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8223440B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 44, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[43:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
