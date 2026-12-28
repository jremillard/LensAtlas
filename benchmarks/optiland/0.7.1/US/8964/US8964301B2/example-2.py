"""US8964301B2/example-2: zoom lens, 15 elements, 1 to 1.29 mm, f/2 to 2.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 124.553
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d12, d16, d18, d27, d31
    1: (1.0, 2.0, 0.794, 3.124, 0.204, 0.026, 0.001069),
    2: (1.19, 2.43, 0.311, 2.566, 1.027, 0.244, 0.001119),
    3: (1.29, 2.63, 0.134, 2.253, 1.425, 0.336, 0.001373),
}


def rows(d12, d16, d18, d27, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (4.11, 0.568, (1.7725, 49.6)),  # 1: stop
        (11.255, 0.01, None),
        (3.081, 0.114, (1.7725, 49.6)),
        (1.579, 0.545, None),
        (5.425, 0.109, (1.7725, 49.6)),  # 5
        (2.008, 0.494, None),
        (-4.671, 0.088, (1.8467, 23.78)),
        (3.97, 0.832, None),
        (-2.204, 0.099, (1.618, 63.33)),
        (11.273, 0.01, None),  # 10
        (10.929, 0.586, (1.5182, 58.9)),
        (-2.123, d12, None),
        (-87.319, 0.248, (1.834, 37.16)),
        (-5.951, 0.038, None),
        (4.07, 0.274, (1.788, 47.37)),  # 15
        (28.959, d16, None),
        (6.234, 0.149, (1.4875, 70.23)),
        (-7.312, d18, None),
        (2.266, 0.152, (1.5955, 39.24)),
        (1.495, 0.15, None),  # 20
        (18.187, 0.174, (1.5163, 64.14)),
        (-3.469, 0.121, None),
        (-1.319, 0.07, (1.8061, 33.27)),
        (3.119, 0.406, (1.497, 81.54)),
        (-1.92, 0.115, None),  # 25
        (7.715, 0.505, (1.4875, 70.23)),
        (-1.85, d27, None),
        (4.552, 0.374, (1.5163, 64.14)),
        (-4.927, 0.987, None),
        (INF, 1.558, (1.5168, 64.2)),  # 30
        (INF, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US8964301B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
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
    lens = build(table, focal / f_number, distance=OBJECT_DISTANCE)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(build(table, focal / f_number)) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
print(json.dumps(out))
