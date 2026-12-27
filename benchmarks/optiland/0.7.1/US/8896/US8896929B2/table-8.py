"""US8896929B2/table-8: zoom lens, 14 elements, 1 to 1.7 mm, f/2.2 to 2.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d7, d12, d16, d20, d24, d28
    1: (1.0, 2.2, 0.5123, 0.0099, 0.1864, 0.3403, 0.0101, 0.000414),
    2: (1.304, 2.47, 0.2655, 0.0417, 0.1888, 0.3052, 0.2577, 0.000539),
    3: (1.7, 2.73, 0.0411, 0.1517, 0.1371, 0.1679, 0.5612, 0.000415),
}


def rows(d7, d12, d16, d20, d24, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (1.2633, 0.1084, (1.713, 53.87)),  # 1: stop
        (-10.4974, 0.1354, None),
        (1.9906, 0.0406, (1.497, 81.54)),
        (0.875, 0.1815, None),
        (-1.0952, 0.0272, (1.7432, 49.34)),  # 5
        (0.6091, 0.0523, (1.80518, 25.42)),
        (1.225, d7, None),
        (1.0884, 0.0227, (1.80518, 25.42)),
        (0.5404, 0.1178, (1.618, 63.33)),
        (-2.5711, 0.0018, None),  # 10
        (0.5761, 0.1079, (1.497, 81.54)),
        (-2.1995, d12, None),
        (0.4, 0.0573, (1.67003, 47.23)),
        (0.493, 0.0351, None),
        (1.33, 0.0216, (1.58144, 40.75)),  # 15
        (0.3267, d16, None),
        (-0.3477, 0.0181, (1.54814, 45.79)),
        (-29.302, 0.045, None),
        (3.6496, 0.0556, (1.801, 34.97)),
        (-0.5268, d20, None),  # 20
        (-0.3358, 0.0235, (1.60342, 38.03)),
        (1.3002, 0.0402, None),
        (1.7202, 0.1096, (1.62041, 60.29)),
        (-0.4595, d24, None),
        (0.866, 0.0593, (1.713, 53.87)),  # 25
        (-31.268, 0.1531, None),
        (INF, 0.4269, (1.51633, 64.14)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8896929B2/table-8")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
print(json.dumps(out))
