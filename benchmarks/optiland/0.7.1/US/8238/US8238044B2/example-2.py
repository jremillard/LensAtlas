"""US8238044B2/example-2: camera lens, 15 elements, 169.987 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 169.987 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (211.2162, 10.5, (1.6779, 55.4)),  # 1
    (-384.5087, 0.9043, None),
    (74.2569, 14.0, (1.49782, 82.52)),
    (1721.783, 1.8085, None),
    (-789.7207, 3.1649, (1.7495, 35.04)),  # 5
    (257.0044, 11.818, None),
    (201.545, 5.0, (1.456, 91.2)),
    (-760.5152, 0.1, None),
    (60.3722, 3.1649, (1.70154, 41.17)),
    (31.6491, 10.0, (1.49782, 82.52)),  # 10
    (89.1239, 4.00001, None),
    (-649.9643, 2.5319, (1.603001, 65.44)),
    (53.1965, 5.0, None),
    (-125.0621, 2.4415, (1.588245, 62.06)),
    (33.658, 4.0, (1.805181, 25.43)),  # 15
    (55.7399, 46.5661, None),
    (INF, 8.19997, None),  # 17: stop
    (69.9907, 7.5, (1.618, 63.37)),
    (-104.2598, 0.4521, None),
    (211.9953, 6.5106, (1.456, 91.2)),  # 20
    (-60.8154, 1.6277, (1.84666, 23.78)),
    (-195.3139, 34.7003, None),
    (-66.8968, 1.8085, (1.7495, 35.04)),
    (55, 2.8101, None),
    (262.6091, 3.8, (1.755199, 27.51)),  # 25
    (-543.4102, 0.0904, None),
    (66.7147, 5.5, (1.805181, 25.43)),
    (-135.4887, 43.9357, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8238044B2/example-2")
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
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
