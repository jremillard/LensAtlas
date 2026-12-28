"""US9804369B2/embodiment-7: zoom lens, 11 elements, 4.82 to 110.69 mm, f/1.65 to 3.5. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d7, d13, d18, d21
    1: (4.82, 1.65, 34.0, 0.6, 28.93, 9.91, 7.12),
    2: (40.34, 3.17, 4.61, 23.36, 6.17, 3.63, 13.39),
    3: (110.69, 3.5, 1.68, 28.35, 1.17, 14.98, 2.05),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    10: (1.636, 0.0, -5.81393e-05, 0.0, -6.42552e-08, 0.0, -7.21516e-08),
    11: (-24.3612, 0.0, -6.17765e-05, 0.0, -2.06892e-06, 0.0, -1.18192e-09),
    15: (-1.05765, 1.14761e-05, 0.0, 3.804e-06, 0.0, 7.82312e-09, 0.0),
    16: (-14.28, 6.34898e-06, 0.0, 4.89347e-06, 0.0, -2.17641e-08, 0.0),
}  # fmt: skip


def rows(d7, d13, d18, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (58.667, 1.25, (1.85478, 24.8)),  # 1
        (34.815, 5.8, (1.497, 81.5)),
        (363.768, 0.15, None),
        (36.159, 3.77, (1.497, 81.5)),
        (119.284, 0.1, None),  # 5
        (32.168, 2.75, (1.6968, 55.5)),
        (71.57, d7, None),
        (49.221, 0.5, (1.95375, 32.3)),
        (6.23, 3.81, None),
        (-15.054, 0.45, (1.85135, 40.1)),  # 10
        (26.942, 0.53, None),
        (24.97, 1.76, (1.95906, 17.5)),
        (-31.085, d13, None),
        (INF, 1.0, None),  # 14: stop
        (10.145, 4.59, (1.58313, 59.5)),  # 15
        (-28.39, 1.81, None),
        (19.093, 0.5, (2.00069, 25.5)),
        (9.428, d18, None),
        (16.746, 3.9, (1.60311, 60.6)),
        (-10.021, 0.5, (2.00069, 25.5)),  # 20
        (-17.101, d21, None),
        (INF, 1.5, (1.515, 70)),
        (INF, 3.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9804369B2/embodiment-7")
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
