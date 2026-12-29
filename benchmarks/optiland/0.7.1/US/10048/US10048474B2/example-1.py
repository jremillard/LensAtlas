"""US10048474B2/example-1: camera lens, 13 elements, 60.72 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 60.72 / 2.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (144.917, 4.5, (1.71819, 48.99)),  # 1
    (-74.106, 0.1, None),
    (36.34, 3.9, (1.71717, 55.11)),
    (263.105, 1.31, None),
    (-98.543, 1.6, (1.84666, 23.78)),  # 5
    (91.577, 0.1, None),
    (31.563, 3.86, (1.497, 81.54)),
    (INF, 2.0, None),
    (145.625, 1.2, (1.83632, 37.52)),
    (19.317, 2.72, None),  # 10
    (-58.516, 1.2, (1.7482, 49.61)),
    (19.221, 3.59, (1.84666, 23.78)),
    (INF, 13.11, None),
    (INF, 15.05, None),  # 14: stop
    (74.677, 3.01, (1.69471, 55.93)),  # 15
    (-35.826, 0.1, None),
    (40.656, 4.0, (1.71828, 55.07)),
    (-28.582, 1.2, (1.84666, 23.78)),
    (222.947, 4.65, None),
    (-341.916, 1.2, (1.55368, 63.72)),  # 20
    (43.767, 6.43, None),
    (-27.685, 1.2, (1.70567, 55.52)),
    (50, 3.15, (1.76659, 28.36)),
    (-47.066, 19.4, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US10048474B2/example-1")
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
