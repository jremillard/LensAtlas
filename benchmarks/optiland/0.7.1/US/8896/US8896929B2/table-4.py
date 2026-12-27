"""US8896929B2/table-4: zoom lens, 15 elements, 1 to 1.6 mm, f/1.8 to 2.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d8, d13, d17, d21, d26, d30
    1: (1.0, 1.8, 0.763, 0.0077, 0.3676, 0.3651, 0.0085, 0.000272),
    2: (1.265, 2.02, 0.4033, 0.0997, 0.3928, 0.3536, 0.2625, 0.000442),
    3: (1.6, 2.26, 0.078, 0.2904, 0.2872, 0.3081, 0.5481, 0.000649),
}


def rows(d8, d13, d17, d21, d26, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (8.2657, 0.1403, (1.71299, 53.87)),  # 1: stop
        (-3.3503, 0.0447, None),
        (3.8824, 0.0471, (1.497, 81.54)),
        (1.0616, 0.2699, None),
        (-1.1631, 0.0406, (1.54814, 45.79)),  # 5
        (1.5485, 0.1369, None),
        (2.1799, 0.0759, (1.84661, 23.78)),
        (8.9482, d8, None),
        (3.8113, 0.043, (1.78472, 25.68)),
        (1.516, 0.1555, (1.63854, 55.38)),  # 10
        (-2.6763, 0.0044, None),
        (1.1765, 0.1338, (1.618, 63.33)),
        (-19.5184, d13, None),
        (0.5651, 0.0962, (1.8061, 33.27)),
        (0.6452, 0.0871, None),  # 15
        (1.6311, 0.0321, (1.60342, 38.03)),
        (0.5133, d17, None),
        (-0.8533, 0.03, (1.68893, 31.07)),
        (1.3668, 0.0043, None),
        (0.9952, 0.1453, (1.8061, 33.27)),  # 20
        (-1.1713, d21, None),
        (-0.5606, 0.0363, (1.84661, 23.78)),
        (1.3607, 0.1863, (1.497, 81.54)),
        (-0.8008, 0.0043, None),
        (5.3268, 0.1211, (1.78472, 25.68)),  # 25
        (-1.3606, d26, None),
        (1.9814, 0.1167, (1.834, 37.16)),
        (-4.0042, 0.4415, None),
        (INF, 0.6397, (1.51633, 64.14)),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8896929B2/table-4")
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
print(json.dumps(out))
