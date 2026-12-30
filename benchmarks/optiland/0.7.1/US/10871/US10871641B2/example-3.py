"""Endoscope objective with an image inside, 13 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.0999899  # from F/10, not given

ROWS = [  # radius, thickness, index
    (INF, 0.4, 1.88299),  # 1
    (INF, 0.1, None),
    (INF, 0.535, 1.72916),
    (-0.489, 0.314, 1.89286),
    (-1.137, 0.081, None),  # 5
    (-4.707, 0.531, 1.7725),
    (-1.382, 0.081, None),
    (9.424, 0.519, 1.8919),
    (-2.946, 0.892, None),
    (1.308, 0.661, 2.001),  # 10
    (14.334, 0.121, None),
    (-13.335, 0.243, 1.89286),
    (0.733, 1.522, None),
    (3.746, 0.243, 1.7847),
    (0.836, 0.734, 1.738),  # 15
    (-2.071, 0.081, None),
    (0.738, 1.05, 1.48749),
    (-3.192, 0.118, None),
    (-0.537, 0.243, 1.84666),
    (1.222, 0.091, None),  # 20
    (-1.755, 0.793, 1.62041),
    (-1.134, 0.081, None),
    (3.343, 0.714, 1.59522),
    (-1.692, 0.243, 1.89286),
    (-2.31, 0.336, None),  # 25
    (INF, 2.799, 1.5592),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10871641B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
lens = build(ROWS, angle=78.3)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
