"""US7924510B2/example-7: camera lens, 6 elements, 5.72 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.72 / 2
HALF_FIELD = 27.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (-18.3554, 0.64931, (1.7725, 49.6)),  # 1
    (5.719, 1.70493, None),
    (28.7135, 3.89585, (1.801, 35)),
    (-11.6287, 0.16985, None),
    (INF, 0.0, None),  # 5: stop
    (7.7658, 3.62302, (1.755, 52.3)),
    (-12.8605, 1.33389, None),
    (-7.6813, 0.66463, (1.92286, 18.9)),
    (8.0697, 0.75476, None),
    (-17.3973, 1.98121, (1.83481, 42.7)),  # 10
    (-6.9902, 0.10087, None),
    (10.2018, 2.42882, (1.804, 46.6)),
    (-24.0046, 5.738022, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7924510B2/example-7")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
