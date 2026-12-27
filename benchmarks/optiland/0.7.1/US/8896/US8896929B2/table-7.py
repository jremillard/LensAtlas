"""US8896929B2/table-7: zoom lens, 15 elements, 1 to 1.7 mm, f/1.7 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d16, d20, d25, d29
    1: (1.0, 1.7, 0.6835, 0.0108, 0.4921, 0.0391, 0.0749, 0.000168),
    2: (1.304, 1.87, 0.387, 0.1457, 0.408, 0.1272, 0.2326, 0.000164),
    3: (1.7, 2.0, 0.1284, 0.4334, 0.3215, 0.2884, 0.1286, 0.000346),
}


def rows(d6, d11, d16, d20, d25, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (3.378, 0.1308, (1.801, 34.97)),  # 1: stop
        (-14.5055, 0.2517, None),
        (7.399, 0.0407, (1.48749, 70.23)),
        (0.8386, 0.2344, None),
        (-1.8291, 0.0386, (1.834, 37.16)),  # 5
        (8.3972, d6, None),
        (3.0928, 0.0404, (1.80518, 25.42)),
        (0.988, 0.2327, (1.7725, 49.6)),
        (-2.6054, 0.0043, None),
        (1.157, 0.1303, (1.618, 63.33)),  # 10
        (5.8673, d11, None),
        (0.837, 0.236, (1.6668, 33.05)),
        (-1.2583, 0.0322, (1.65412, 39.68)),
        (0.5188, 0.1559, None),
        (-1.0458, 0.03, (1.60342, 38.03)),  # 15
        (-24.647, d16, None),
        (14.0362, 0.085, (1.80518, 25.42)),
        (-1.9729, 0.0517, None),
        (0.8783, 0.1813, (1.497, 81.61)),
        (-11.3473, d20, None),  # 20
        (1.4794, 0.0257, (1.51742, 52.43)),
        (0.5758, 0.1867, None),
        (-0.6942, 0.0291, (1.7552, 27.51)),
        (1.2296, 0.1828, (1.72916, 54.68)),
        (-0.8469, d25, None),  # 25
        (1.2047, 0.118, (1.7725, 49.6)),
        (-6.8317, 0.343, None),
        (INF, 0.6216, (1.51633, 64.14)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8896929B2/table-7")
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
print(json.dumps(out))
