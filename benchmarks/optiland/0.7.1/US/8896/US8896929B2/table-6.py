"""US8896929B2/table-6: zoom lens, 15 elements, 1 to 1.7 mm, f/1.7 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d15, d20, d25, d29
    1: (1.0, 1.7, 0.7224, 0.0109, 0.6294, 0.0407, 0.0108, 0.000011),
    2: (1.304, 1.85, 0.4319, 0.1616, 0.5297, 0.1236, 0.1674, 0.000031),
    3: (1.7, 2.0, 0.1836, 0.4729, 0.4212, 0.2648, 0.0716, 0.000137),
}


def rows(d6, d11, d15, d20, d25, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (4.6017, 0.1165, (1.80518, 25.42)),  # 1: stop
        (-5.6641, 0.0626, None),
        (7.7234, 0.0409, (1.497, 81.61)),
        (0.9738, 0.2088, None),
        (-1.5001, 0.0387, (1.6668, 33.05)),  # 5
        (3.1154, d6, None),
        (2.8057, 0.165, (1.7725, 49.6)),
        (-2.1564, 0.0043, None),
        (1.1971, 0.2299, (1.618, 63.33)),
        (-1.9137, 0.0398, (1.78472, 25.68)),  # 10
        (8.4655, d11, None),
        (0.9333, 0.1951, (1.60311, 60.64)),
        (0.5644, 0.1931, None),
        (-0.9834, 0.0301, (1.6134, 44.27)),
        (-6.4588, d15, None),  # 15
        (7.0306, 0.094, (1.80809, 22.76)),
        (-2.0842, 0.0043, None),
        (0.9543, 0.1959, (1.497, 81.61)),
        (-1.5681, 0.0366, (1.51742, 52.43)),
        (-6.8326, d20, None),  # 20
        (1.8482, 0.0534, (1.51742, 52.43)),
        (0.5759, 0.3077, None),
        (-0.7127, 0.0292, (1.78472, 25.68)),
        (1.4817, 0.1733, (1.72916, 54.68)),
        (-0.8505, d25, None),  # 25
        (1.207, 0.1206, (1.7725, 49.6)),
        (-6.044, 0.3443, None),
        (INF, 0.6235, (1.51633, 64.14)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8896929B2/table-6")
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
