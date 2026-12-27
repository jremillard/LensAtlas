"""US12791833B2/example-16: camera lens, 11 elements, 8.23 mm, f/5.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 8.23 / 5.61

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.1392, 1.0946, (1.80809, 22.76)),  # 1
    (5.8451, 1.6121, None),
    (25.5645, 0.9998, (1.79952, 42.22)),
    (8.9891, 1.3383, None),
    (77.8199, 1.0098, (1.52841, 76.45)),  # 5
    (7.2538, 3.4655, (1.834, 37.17)),
    (-14.3186, 0.0998, None),
    (7.689, 1.0002, (1.52841, 76.45)),
    (3.3304, 0.9741, None),
    (5.7444, 1.7813, (1.7936, 37.09)),  # 10
    (7.5207, 1.2303, None),
    (INF, 0.5001, None),  # 12: stop
    (-116.1415, 2.6039, (1.6993, 51.11)),
    (-5.8103, 0.1002, None),
    (42.3949, 0.9998, (1.80809, 22.76)),  # 15
    (8.2156, 2.0866, None),
    (17.0968, 4.1715, (1.552, 70.7)),
    (-6.8527, 0.7498, (2.001, 29.14)),
    (-12.1684, 1.7717, None),
    (-179.4528, 2.4181, (1.6993, 51.11)),  # 20
    (-19.4776, 4.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 2.0, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 1.4015, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12791833B2/example-16")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[20:-1])
)
print(json.dumps(out))
