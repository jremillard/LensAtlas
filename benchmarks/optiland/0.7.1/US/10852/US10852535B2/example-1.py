"""US10852535B2/example-1: telephoto lens, 16 elements, 242.52 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 242.52 / 4.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (436.2065, 4.3542, (1.48749, 70.24)),  # 1
    (-436.2065, 0.2438, None),
    (90.3149, 9.1985, (1.497, 81.54)),
    (-303.039, 1.9496, (1.6516, 58.62)),
    (192.7307, 1.3619, None),  # 5
    (53.259, 2.0706, (1.51742, 52.43)),
    (35.0424, 10.6348, (1.497, 81.54)),
    (103.2588, 10.1387, None),
    (58.2805, 4.3382, (1.90366, 31.31)),
    (125.5233, 1.9418, (1.8061, 40.93)),  # 10
    (35.6304, 16.9295, None),
    (42.8907, 2.2673, (1.56732, 42.82)),
    (30.2253, 6.884, (1.43875, 94.66)),
    (438.6286, 8.2402, None),
    (INF, 3.6368, None),  # 15: stop
    (357.1219, 1.0199, (1.8515, 40.78)),
    (50.003, 3.1226, None),
    (-78.3563, 0.958, (1.72916, 54.09)),
    (35.9157, 3.2645, (1.84666, 23.78)),
    (118.8928, 6.32, None),  # 20
    (122.1512, 2.6266, (1.89286, 20.36)),
    (50.0834, 8.2404, (1.651, 56.24)),
    (-108.8489, 19.9574, None),
    (135.4182, 5.0025, (1.62588, 35.7)),
    (-95.7474, 16.7689, None),  # 25
    (-108.9483, 1.493, (1.6993, 51.11)),
    (-787.3933, 62.97, None),
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 5.8797, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10852535B2/example-1")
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[26:-1])
)
print(json.dumps(out))
