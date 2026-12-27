"""US8896929B2/table-9: zoom lens, 15 elements, 1 to 1.7 mm, f/2.2 to 3.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d9, d14, d18, d22, d26, d30
    1: (1.0, 2.2, 0.6084, 0.0774, 0.0589, 0.1455, 0.092, 0.000123),
    2: (1.304, 2.51, 0.3068, 0.0944, 0.1543, 0.1773, 0.2494, 0.000143),
    3: (1.7, 3.02, 0.0445, 0.0219, 0.342, 0.5124, 0.0613, 0.000234),
}


def rows(d9, d14, d18, d22, d26, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (2.2285, 0.107, (1.72342, 37.95)),  # 1: stop
        (-23.7984, 0.3925, None),
        (-15.5977, 0.0408, (1.497, 81.54)),
        (1.0422, 0.2685, None),
        (3.6444, 0.0552, (1.58913, 61.14)),  # 5
        (-7.5053, 0.0492, None),
        (-1.3709, 0.0427, (1.72047, 34.71)),
        (0.6475, 0.0619, (1.7552, 27.51)),
        (3.0062, d9, None),
        (4.1742, 0.0281, (1.64769, 33.79)),  # 10
        (0.6615, 0.1271, (1.497, 81.54)),
        (-1.9792, 0.0028, None),
        (0.7586, 0.1113, (1.58913, 61.14)),
        (-4.4004, d14, None),
        (0.6816, 0.0638, (1.6968, 55.53)),  # 15
        (0.8205, 0.0207, None),
        (1.2045, 0.0486, (1.51742, 52.43)),
        (0.4353, d18, None),
        (0.5136, 0.1439, (1.7725, 49.6)),
        (-7.0378, 0.0049, None),  # 20
        (-4.229, 0.0336, (1.51742, 52.43)),
        (0.3983, d22, None),
        (-0.4797, 0.0342, (1.53172, 48.84)),
        (0.6889, 0.0687, None),
        (0.9798, 0.1648, (1.497, 81.54)),  # 25
        (-0.5838, d26, None),
        (1.2248, 0.0975, (1.7725, 49.6)),
        (-3.9486, 0.2649, None),
        (INF, 0.4178, (1.51633, 64.14)),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8896929B2/table-9")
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
