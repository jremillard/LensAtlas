"""US8405906B2/table-2: camera lens, 18 elements, 71.4 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 71.4 / 2.9
HALF_FIELD = 17.36

ROWS = [  # radius, thickness, (index, Abbe number)
    (135.1468, 2.2, (1.84666, 23.78)),  # 1
    (84.9511, 10.0, (1.58913, 61.16)),
    (-813.1564, 0.2, None),
    (113.3913, 7.0, (1.5186, 69.98)),
    (743.8242, 5.92, None),  # 5
    (-2245.4292, 2.0, (1.816, 46.62)),
    (56.2633, 8.71, None),
    (-61.9401, 2.0, (1.7432, 49.31)),
    (54.9894, 6.58, (1.84666, 23.78)),
    (-499.2235, 45.4, None),  # 10
    (-368.4063, 3.0, (1.84666, 23.78)),
    (-191.2623, 0.1, None),
    (140.9456, 8.53, (1.49782, 82.52)),
    (-47.6116, 2.0, (1.71736, 29.52)),
    (-86.4134, 29.97, None),  # 15
    (INF, 1.0, None),  # 16: stop
    (59.0174, 6.31, (1.62299, 58.22)),
    (-140.9788, 2.0, (1.69895, 30.13)),
    (-1550.1599, 7.11, None),
    (42.678, 5.82, (1.49782, 82.52)),  # 20
    (255.8094, 4.21, None),
    (-249.8902, 7.0, (1.84666, 23.78)),
    (-54.1617, 2.0, (1.6228, 57.03)),
    (39.8633, 4.72, None),
    (-101.2003, 2.0, (1.84666, 23.78)),  # 25
    (47.6125, 3.8, None),
    (257.6495, 4.2, (1.61293, 36.96)),
    (-53.9609, 0.1, None),
    (53.2999, 2.0, (1.49782, 82.52)),
    (46.7243, 24.04, None),  # 30
    (51.0023, 7.56, (1.49782, 82.52)),
    (-500.0, 42.0895, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8405906B2/table-2")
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
